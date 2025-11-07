# accounts/forms.py
from django.contrib.auth.forms import UserCreationForm
# from django.contrib.auth import get_user_model
from .models import CustomUser
class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomUser         # 或者直接写 accounts.models.CustomUser
        fields = ('username', 'email','password1','password2')    # 教材里需要哪些就列哪些

