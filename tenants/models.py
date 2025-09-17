from django.db import models

# Create your models here.
from django_tenants.models import TenantMixin, DomainMixin

class Tenant(TenantMixin):
    """
    Modelo tenant: schema_name (provisto por TenantMixin) será el nombre del esquema.
    auto_create_schema = True hace que al guardar se cree el schema automáticamente.
    """
    name = models.CharField(max_length=100)
    paid_until = models.DateField(null=True, blank=True)
    on_trial = models.BooleanField(default=True)
    created_on = models.DateTimeField(auto_now_add=True)

    auto_create_schema = True

    def __str__(self):
        return f"{self.name} ({self.schema_name})"

class Domain(DomainMixin):
    """
    DomainMixin ya trae campos: domain, tenant (FK), is_primary, etc.
    Usamos este modelo para mapear hostnames a tenants.
    """
    def __str__(self):
        return self.domain