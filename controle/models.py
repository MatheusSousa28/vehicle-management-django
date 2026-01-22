from django.db import models
from django.contrib.auth.models import User

class Veiculo(models.Model):
    placa = models.CharField(max_length=10)
    marca = models.CharField(max_length=50)
    modelo = models.CharField(max_length=50)
    ano = models.IntegerField()
    proprietario = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.modelo} - {self.placa}"


class Manutencao(models.Model):
    veiculo = models.ForeignKey(Veiculo, on_delete=models.CASCADE)
    data = models.DateField()
    descricao = models.TextField()
    custo = models.DecimalField(max_digits=8, decimal_places=2)
    tipo = models.CharField(
        max_length=20,
        choices=[
            ('Preventiva', 'Preventiva'),
            ('Corretiva', 'Corretiva')
        ]
    )

    def __str__(self):
        return f"{self.veiculo.placa} - {self.data}"

