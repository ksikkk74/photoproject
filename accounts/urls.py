# accounts/urls.py
from django.urls import path
from . import views
from django.contrib.auth import views as auth_views
app_name = 'accounts'   # ← 命名空间

urlpatterns = [
    path('signup/',
          views.SignUpView.as_view(), 
          name='signup'),
    path('signup_success/',
          views.SignUpSuccessView.as_view(),
          name='signup_success'),
     path('login/',
           auth_views.LoginView.as_view(template_name='login.html'),
           name='login'
           ),
    path('logout/', 
            auth_views.LogoutView.as_view(template_name='logout.html'),
            name='logout'
            ),

    # 登录/登出
    # path('login/',  auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    # path('logout/', auth_views.LogoutView.as_view(
    #     template_name='registration/logged_out.html'  # 显示“ログアウトしました”页
    # ), name='logout'),
    path('reset/<uidb64>/<token>/',
          auth_views.PasswordResetConfirmView.as_view(
              template_name="password_reset_form.html"),
    name="password_reset_confirm"),
    # パスワードリセット完了ページ
    path("reset/done/",
          auth_views.PasswordResetCompleteView.as_view(
              template_name="password_reset_done.html"),
    name="password_reset_complete"),


]
