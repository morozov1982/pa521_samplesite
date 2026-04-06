from django.urls import path, include
from django.views.generic.edit import CreateView
from rest_framework.routers import DefaultRouter

from bboard.models import Bb
from bboard.views import (index, by_rubric, BbCreateView,
                          add, add_save, add_and_save, bb_detail,
                          BbRubricBbsView, IndexView, BbDetailView, BbDeleteView,
                          api_rubrics, api_rubrics_detail,
                          APIRubrics, APIRubricDetail, APIRubricViewSet)

app_name = 'bboard'

router = DefaultRouter()
router.register('rubrics', APIRubricViewSet)

urlpatterns = [
    # path('api/v1/rubrics/<int:pk>/', api_rubrics_detail),
    # path('api/v1/rubrics/

    # path('api/v1/rubrics/<int:pk>/', APIRubricDetail.as_view()),
    # path('api/v1/rubrics/', APIRubrics.as_view()),

    path('api/v1/', include(router.urls)),

    path('add/', BbCreateView.as_view(), name='add'),
    # path('add/', CreateView.as_view(model=Bb,
    #                                 template_name='create.html',
    #                                 fields='__all__'), name='add'),

    # path('add/', add_and_save, name='add'),

    # path('rubric/<int:rubric_id>/', by_rubric, name='by_rubric'),
    path('rubric/<int:rubric_id>/', BbRubricBbsView.as_view(), name='by_rubric'),

    # path('bb/<int:bb_id>/', bb_detail, name='bb_detail'),
    path('bb/<int:pk>/', BbDetailView.as_view(), name='bb_detail'),
    path('bb/delete/<int:pk>/', BbDeleteView.as_view(), name='bb_delete'),

    path('', index, name='index'),
    # path('', IndexView.as_view(), name='index'),
]
