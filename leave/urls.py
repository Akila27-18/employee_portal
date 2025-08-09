from django.urls import path
from .views import LeaveListView, LeaveDetailView, LeaveCreateView, LeaveUpdateView, LeaveDeleteView

urlpatterns = [
    path('', LeaveListView.as_view(), name='leave-list'),
    path('<int:pk>/', LeaveDetailView.as_view(), name='leave-detail'),
    path('new/', LeaveCreateView.as_view(), name='leave-create'),
    path('<int:pk>/edit/', LeaveUpdateView.as_view(), name='leave-update'),
    path('<int:pk>/delete/', LeaveDeleteView.as_view(), name='leave-delete'),
]
