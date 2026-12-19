from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from django import forms
from django.forms.boundfield import BoundField

class MduiBoundField(BoundField):
    @property
    def template_name(self):
        if self.field.widget.input_type == 'file':
            return 'widgets/file_field.html'

        return 'widgets/mdui_text_field.html' # fields should be rendered by this template

class MduiAuthenticationForm(AuthenticationForm):
    
    bound_field_class = MduiBoundField

class RegistrationForm(UserCreationForm):

    bound_field_class = MduiBoundField
    
    phone = forms.CharField(
        max_length=20,
        required=False,
        label='شماره موبایل'
    )

    image = forms.ImageField(
        required=False,
        label='تصویر پروفایل'
    )
    
    class Meta(UserCreationForm.Meta):
        model = User
        fields = (
            'username',
            'first_name',
            'last_name',
            'email',
        )

class ProfileForm(forms.ModelForm):
    bound_field_class = MduiBoundField

    phone = forms.CharField(
        max_length=20,
        required=False,
        label='شماره موبایل'
    )

    image = forms.ImageField(
        required=False,
        label='تصویر پروفایل'
    )

    class Meta:
        model = User
        fields = (
            'first_name',
            'last_name',
            'email',
        )
        