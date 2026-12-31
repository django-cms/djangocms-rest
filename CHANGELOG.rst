=========
Changelog
=========

1.3.1 (31-12-2026)
==================

**Security release.** All users who use ``login_required`` pages or page view
restrictions are advised to upgrade.

* fix: Enforce a page's ``login_required`` flag in the API (CWE-862, missing
  authorization). Anonymous users could read the full content of login-required
  pages through the page detail and placeholder endpoints. The page search endpoint
  additionally listed title, path and metadata of login-required and view-restricted
  pages. All page endpoints now apply the same check.

Thanks to Vishal Belbase for reporting this issue privately to
security@django-cms.org and for providing a proof of concept and a suggested fix.


1.3.0 (12-08-2026)
==================

* feat: Allow django cms apps to register for rest support by @fsbraun in https://github.com/django-cms/djangocms-rest/pull/115
* feat: add SPECTACULAR_SETTINGS with dynamic version tracking by @metaforx in https://github.com/django-cms/djangocms-rest/pull/108
* fix: update PluginDefinitionSerializer by @metaforx in https://github.com/django-cms/djangocms-rest/pull/105
* fix: Removed test and dev dependencies from actual runtime dependencies by @fsbraun in https://github.com/django-cms/djangocms-rest/pull/112
* docs: update endpoint specs by @metaforx in https://github.com/django-cms/djangocms-rest/pull/107
* docs: update changelog for 1.2.0 release by @metaforx in https://github.com/django-cms/djangocms-rest/pull/109
* docs: Strengthen diataxis structure by @fsbraun in https://github.com/django-cms/djangocms-rest/pull/113


1.2.0 (14-05-2026)
==================

* feat: expose-parent_plugin_type-and-id by @metaforx in https://github.com/django-cms/djangocms-rest/pull/103


1.1.0 (10-04-2026)
==================

* feat: django CMS 5.1 support
* feat: Add health check endpoint and documentation by @metaforx in https://github.com/django-cms/djangocms-rest/pull/95
* fix: OpenAPI endpoint naming respects user URL paths by @metaforx in https://github.com/django-cms/djangocms-rest/pull/96


1.0.0 (31-12-2025)
==================

* feat: Add site middleware by @metaforx in https://github.com/django-cms/djangocms-rest/pull/50
* feat: Add menu endpoints by @fsbraun in https://github.com/django-cms/djangocms-rest/pull/49
* feat: add OpenAPI support for "preview" query parameter by @metaforx in https://github.com/django-cms/djangocms-rest/pull/53
* feat: Add `path` field to menu endpoints by @fsbraun in https://github.com/django-cms/djangocms-rest/pull/65
* feat: Add Django 6.0 support to CI by @vinitkumar in https://github.com/django-cms/djangocms-rest/pull/72
* feat: Add readthedocs support by @fsbraun in https://github.com/django-cms/djangocms-rest/pull/75
* feat: Remove PlaceholderRelationSerializer and add Placeholder content instead by @fsbraun in https://github.com/django-cms/djangocms-rest/pull/73
* feat: add package data configuration for static and template files by @metaforx in https://github.com/django-cms/djangocms-rest/pull/81
* feat: Add page search endpoint by @fsbraun in https://github.com/django-cms/djangocms-rest/pull/64
* feat: Preserve placeholder order by @metaforx in https://github.com/django-cms/djangocms-rest/pull/83
* refactor: add distinct operationId in openapi schema for menu endpoint by @metaforx in https://github.com/django-cms/djangocms-rest/pull/80
* fix: OpenAPI schema for nested navigation by @metaforx in https://github.com/django-cms/djangocms-rest/pull/58
* fix: Page serializer returned null for empty meta_description by @fsbraun in https://github.com/django-cms/djangocms-rest/pull/56
* fix: Add menu endpoint with root_id for the root page by @fsbraun in https://github.com/django-cms/djangocms-rest/pull/57
* fix: Respect ?preview for menu views by @fsbraun in https://github.com/django-cms/djangocms-rest/pull/70
* fix: Check for toolbar attribute before setting preview mode on `?preview=1` request by @fsbraun in https://github.com/django-cms/djangocms-rest/pull/71
* fix: try to fix the issue with coverage files not uploading by @vinitkumar in https://github.com/django-cms/djangocms-rest/pull/74
* fix: readthedocs build by @fsbraun in https://github.com/django-cms/djangocms-rest/pull/76
* fix: Add page path to node attributes by @fsbraun in https://github.com/django-cms/djangocms-rest/pull/78
* fix: Add tests to verify caching behavior by @fsbraun in https://github.com/django-cms/djangocms-rest/pull/85


0.8.1
=====
* fix: Package data was missing from wheel

0.8.0
=====
* fix: Update github actions and readme by @fsbraun in https://github.com/django-cms/djangocms-rest/pull/12
* fix: Update test requirements by @fsbraun in https://github.com/django-cms/djangocms-rest/pull/25
* feat: Refactoring for improved Open API & typing support (allows: automatic schema generation) by @metaforx in https://github.com/django-cms/djangocms-rest/pull/20
* docs: update docs by @metaforx in https://github.com/django-cms/djangocms-rest/pull/26
* feat: add public language support by @metaforx in https://github.com/django-cms/djangocms-rest/pull/27
* feat: update code to support Django CMS 5 by @metaforx in https://github.com/django-cms/djangocms-rest/pull/29
* fix: Enable caching for placeholder serialization and rendering. by @metaforx in https://github.com/django-cms/djangocms-rest/pull/31
* fix: open api schema validation by @metaforx in https://github.com/django-cms/djangocms-rest/pull/34
* feat: extend page serializer with additional page fields by @metaforx in https://github.com/django-cms/djangocms-rest/pull/35
* feat: frontend URL handling with absolute URL generation. by @metaforx in https://github.com/django-cms/djangocms-rest/pull/36
* docs: Update readme by @fsbraun in https://github.com/django-cms/djangocms-rest/pull/39
* feat: Add RESTRenderer by @fsbraun in https://github.com/django-cms/djangocms-rest/pull/42

**New Contributors**
* @PeterW-LWL made their first contribution in https://github.com/django-cms/djangocms-rest/pull/22

**Full Changelog**: https://github.com/django-cms/djangocms-rest/commits/0.8.0

0.1.0
=====

* Basic functionality for placeholders
