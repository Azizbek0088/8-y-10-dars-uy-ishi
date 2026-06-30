from django.urls import path, include
from .views import CarBrandViewSet, CarViewSet, CommentViewSet, CarCreatedCountryViewSet

from rest_framework.routers import SimpleRouter

router = SimpleRouter()
router.register('address', CarCreatedCountryViewSet)
router.register('carbrands', CarBrandViewSet)
router.register('cars', CarViewSet)
router.register('comments', CommentViewSet)

urlpatterns = [
    path('', include(router.urls))

    # path('carbrands/',CarBrandViewSet.as_view({'get':'list','post':'create'})),
    # path('carbrands/<int:pk>/', CarBrandViewSet.as_view({'get':'retrieve', 'put':'update', 'patch':'partial_update','delete':'destroy'}))





    # path('brands/', CarBrandApiViews.as_view()),
    # path('brands/<int:pk>/', CarBrandDetailView.as_view()),
    #
    # path('cars/', CarApiViews.as_view()),
    # path('cars/<int:pk>/', CarDetailViews.as_view()),
    # path('cars/<int:car_id>/comments/', CommentApiViews.as_view()),
    # path('cars/<int:car_id>/comments/<int:pk>/', CommentDetailViews.as_view()),
]