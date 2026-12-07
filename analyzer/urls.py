
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from . import learning_views

urlpatterns = [
    path('', views.home, name='home'),

    path('signup/', views.signup, name='signup'),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='analyzer/login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    path('dashboard/', views.dashboard, name='dashboard'),
    path('analyze/', views.analyze, name='analyze'),
    path('simulate/', views.simulate, name='simulate'),
    path('history/', views.history, name='history'),

    path('learning/', learning_views.learning_dashboard, name='learning_dashboard'),
path('learning/history/', learning_views.learning_history, name='learning_history'),
path('learning/skill/<int:skill_id>/', learning_views.skill_learning, name='skill_learning'),
path('learning/topic/<int:topic_id>/complete/', learning_views.mark_topic_complete, name='mark_topic_complete'),
path('assessment/skill/<int:skill_id>/', learning_views.take_assessment, name='initial_assessment'),
path('assessment/topic/<int:skill_id>/<int:topic_id>/', learning_views.take_assessment, name='topic_assessment'),
]
