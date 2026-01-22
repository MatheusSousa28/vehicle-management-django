from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User
from .models import Veiculo, Manutencao

BASE_INPUT_CLASSES = (
    "w-full "
    "border border-gray-300 "
    "rounded "
    "px-3 py-2 "
    "bg-white "
    "text-gray-900 "
    "focus:outline-none "
    "focus:ring focus:ring-purple-300"
)

class CadastroForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({
                "class": BASE_INPUT_CLASSES
            })


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['username'].widget.attrs.update({
            'class': BASE_INPUT_CLASSES
        })
        self.fields['password'].widget.attrs.update({
            'class': BASE_INPUT_CLASSES
        })


class VeiculoForm(forms.ModelForm):
    class Meta:
        model = Veiculo
        fields = ['placa', 'marca', 'modelo', 'ano']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        base_classes = (
            "w-full border border-gray-300 rounded "
            "px-3 py-2 bg-white text-gray-900 "
            "focus:outline-none focus:ring focus:ring-purple-300"
        )

        for field in self.fields.values():
            field.widget.attrs.update({
                "class": base_classes
            })


class ManutencaoForm(forms.ModelForm):
    class Meta:
        model = Manutencao
        fields = ['veiculo', 'data', 'descricao', 'custo', 'tipo']
        widgets = {
            'data': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': 'w-full border rounded px-3 py-2'
                }
            ),
        }
    def __init__(self, *args, **kwargs):
        user = kwargs.pop('user', None)
        super().__init__(*args, **kwargs)

        base_classes = (
            "w-full border border-gray-300 rounded "
            "px-3 py-2 bg-white text-gray-900 "
            "focus:outline-none focus:ring focus:ring-purple-300"
        )

        for field in self.fields.values():
            field.widget.attrs.update({
                "class": base_classes
            })

        if user:
            self.fields['veiculo'].queryset = Veiculo.objects.filter(
                proprietario=user
            )