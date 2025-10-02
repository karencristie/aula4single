from django.db import models

class Cliente(models.Model):
    nome = models.CharField(max_length=100)  # nome do cliente
    cpf = models.CharField(max_length=14, unique=True)  # CPF formatado: 000.000.000-00, único
    rg = models.CharField(max_length=20, blank=True, null=True)  # RG pode ser opcional
    email = models.EmailField(unique=True)  # email, único e validado
    telefone = models.CharField(max_length=20, blank=True, null=True)  # telefone opcional
    endereco = models.TextField(blank=True, null=True)  # endereço pode ser texto maior
    data_nascimento = models.DateField()  # data de nascimento
    SEXO_CHOICES = [
        ('M', 'Masculino'),
        ('F', 'Feminino'),
        ('O', 'Outro'),
    ]
    sexo = models.CharField(max_length=1, choices=SEXO_CHOICES)  # campo sexo com escolhas
    ativo = models.BooleanField(default=True)  # se o cliente está ativo
    criado_em = models.DateTimeField(auto_now_add=True)  # data de criação automática
    atualizado_em = models.DateTimeField(auto_now=True)  # data de atualização automática

    def __str__(self):
        return self.nome