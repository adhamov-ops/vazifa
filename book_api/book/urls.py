from rest_framework.routers import SimpleRouter,DefaultRouter

from .views import BookViewSet,CategoryViewSet

router = SimpleRouter()
router.register('categories',CategoryViewSet)
router.register('books',BookViewSet)

urlpatterns = router.urls