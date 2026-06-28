"""Urls for `{{ app_name }}` app."""

# Default app name to use for namespacing this app's URLs.
# (a template url must include `{{ app_name }}:` as a prefix to reach here).
# See https://docs.djangoproject.com/en/6.0/topics/http/urls/#url-namespaces-and-included-urlconfs


from django.urls import path, include


# import your views here



app_name = "{{ app_name }}"

urlpatterns = [
    # Standard view paths and other includes can go here!
]