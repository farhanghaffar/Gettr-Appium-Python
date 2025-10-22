from ..exceptions.platform_exceptions import PlatformSupportError
from ..pages.android.login_page import AndroidLoginPage
from ..pages.ios.login_page import IOSLoginPage
from ..pages.android.search_page import AndroidSearchPage

def get_login_page(*, platform, driver, logger, **kwargs):
    if platform.lower() == "android":
        return AndroidLoginPage(driver=driver, logger=logger, **kwargs)
    elif platform.lower() == "ios":
        return IOSLoginPage(driver=driver, logger=logger, **kwargs)
    else:
        raise PlatformSupportError("Unsupported Platform", field_name="platform")

def get_search_page(*, platform, driver, logger, **kwargs):
    if platform.lower() == "android":
        return AndroidSearchPage(driver=driver, logger=logger, **kwargs)
    else:
        raise PlatformSupportError("Unsupported Platform", field_name="platform")
