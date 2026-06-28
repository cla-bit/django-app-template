"""Apps Configuration for `{{ app_name }}` app."""

# For details on apps configs, see:
# https://docs.djangoproject.com/en/6.0/ref/applications/#django.apps.AppConfig


from django.apps import AppConfig


class {{ camel_case_app_name }}Config(AppConfig):
    """App config for {{ app_name }}."""

    default_auto_field = "django.db.models.BigAutoField"
    {% if name %}
    name = "{{ name }}.{{ app_name }}"
    models_module = "{{ name }}.{{ app_name }}.models"
    {% else %}
    name = "{{ app_name }}"
    models_module = "{{ app_name }}.models"
    {% endif %}

    def ready(self):
        """Ready method for `{{ app_name }}` app startup."""
        # Import signals module to wire up your signal receivers.
        # https://docs.djangoproject.com/en/6.0/topics/signals/#connecting-receiver-functions
        pass


