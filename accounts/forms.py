from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.forms.boundfield import BoundField

class MduiBoundField(BoundField):
    @property
    def template_name(self):
        return 'widgets/mdui_text_field.html' # fields should be rendered by this template

class RegistrationForm(UserCreationForm):

    bound_field_class = MduiBoundField
    class Meta(UserCreationForm.Meta):
        model = User
        fields = (
            'username',
            'first_name',
            'last_name',
            'email',
        )