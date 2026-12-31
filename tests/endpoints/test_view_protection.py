from django.contrib.auth import get_user_model
from django.contrib.contenttypes.models import ContentType
from django.test import override_settings

from cms.api import add_plugin, create_page
from cms.models import ACCESS_PAGE, PageContent, PagePermission

from rest_framework.reverse import reverse

from tests.base import BaseCMSRestTestCase

User = get_user_model()


class ViewProtectionTestCase(BaseCMSRestTestCase):
    """Pages with ``login_required`` or view restrictions must not leak through the API."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.member = User.objects.create_user(username="member", password="testpass")
        cls.staff = User.objects.create_user(username="editor", password="testpass", is_staff=True)

        cls.login_page = create_page("members area", "INHERIT", "en", slug="members", login_required=True)
        cls.login_placeholder = cls.login_page.get_placeholders("en").get(slot="content")
        add_plugin(cls.login_placeholder, "TextPlugin", "en", body="<p>members only</p>")

        cls.restricted_page = create_page("restricted zebra", "INHERIT", "en", slug="restricted")
        cls.restricted_placeholder = cls.restricted_page.get_placeholders("en").get(slot="content")
        add_plugin(cls.restricted_placeholder, "TextPlugin", "en", body="<p>staff only</p>")
        PagePermission.objects.create(page=cls.restricted_page, user=cls.staff, can_view=True, grant_on=ACCESS_PAGE)

    @classmethod
    def tearDownClass(cls):
        cls.member.delete()
        cls.staff.delete()
        super().tearDownClass()

    def _detail_url(self, path):
        return reverse("page-detail", kwargs={"language": "en", "path": path})

    def _placeholder_url(self, placeholder):
        return reverse(
            "placeholder-detail",
            kwargs={
                "language": "en",
                "content_type_id": ContentType.objects.get_for_model(PageContent).pk,
                "object_id": placeholder.object_id,
                "slot": placeholder.slot,
            },
        )

    def _search(self, term):
        response = self.client.get(reverse("page-search", kwargs={"language": "en"}), {"q": term})
        self.assertEqual(response.status_code, 200)
        return [result["path"] for result in response.json()["results"]]

    # login_required

    def test_login_required_page_detail_anonymous(self):
        response = self.client.get(self._detail_url("members"))
        self.assertIn(response.status_code, (401, 403))
        self.assertNotIn("members area", response.content.decode())

    def test_login_required_placeholder_anonymous(self):
        response = self.client.get(self._placeholder_url(self.login_placeholder))
        self.assertEqual(response.status_code, 404)
        self.assertNotIn("members only", response.content.decode())

    def test_login_required_search_anonymous(self):
        self.assertEqual(self._search("members"), [])

    def test_login_required_authenticated(self):
        self.client.force_login(self.member)

        response = self.client.get(self._detail_url("members"))
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.json()["login_required"])

        response = self.client.get(self._placeholder_url(self.login_placeholder))
        self.assertEqual(response.status_code, 200)
        self.assertIn("members only", response.content.decode())

        self.assertEqual(self._search("members"), ["members"])

    # view restrictions

    @override_settings(CMS_PERMISSION=True)
    def test_view_restricted_page_anonymous(self):
        response = self.client.get(self._detail_url("restricted"))
        self.assertIn(response.status_code, (401, 403))

        response = self.client.get(self._placeholder_url(self.restricted_placeholder))
        self.assertEqual(response.status_code, 404)

        self.assertEqual(self._search("zebra"), [])

    @override_settings(CMS_PERMISSION=True)
    def test_view_restricted_page_other_user(self):
        self.client.force_login(self.member)

        self.assertEqual(self.client.get(self._detail_url("restricted")).status_code, 403)
        self.assertEqual(self.client.get(self._placeholder_url(self.restricted_placeholder)).status_code, 404)
        self.assertEqual(self._search("zebra"), [])

    @override_settings(CMS_PERMISSION=True)
    def test_view_restricted_page_permitted_user(self):
        self.client.force_login(self.staff)

        self.assertEqual(self.client.get(self._detail_url("restricted")).status_code, 200)
        response = self.client.get(self._placeholder_url(self.restricted_placeholder))
        self.assertEqual(response.status_code, 200)
        self.assertIn("staff only", response.content.decode())
        self.assertEqual(self._search("zebra"), ["restricted"])
