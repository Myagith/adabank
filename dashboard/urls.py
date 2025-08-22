from django.urls import path
from .views import DashboardHomeView, ChartDataView

urlpatterns = [
    path('', DashboardHomeView.as_view(), name='dashboard_home'),
    path('charts/data/', ChartDataView.as_view(), name='chart_data'),
]