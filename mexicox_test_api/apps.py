from openedx.core.djangoapps.plugins import PluginConfig

class MexicoxTestApiConfig(PluginConfig):
    name = "mexicox_test_api"

    plugin_app = {
        "url_config": {
            "lms.djangoapp": {
                "namespace": "mexicox_test_api",
                "relative_path": "urls",
            }
        }
    }
