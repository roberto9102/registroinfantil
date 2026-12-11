from rest_framework import serializers
from .models import Usuario
from django.contrib.auth.password_validation import validate_password

class MeSerializer(serializers.ModelSerializer):
    personal_localidad_id = serializers.IntegerField(source='personal.localidad.id',read_only=True)
    class Meta:
        model = Usuario
        fields = [
            'id',
            'username',
            'rol',
            'personal_id',
            'madre_id',
            'personal_localidad_id'
        ]

class UsuarioSerializer(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True,required=True)
    personal_nombre = serializers.CharField(source='personal.nombre',read_only=True)
    madre_nombre = serializers.CharField(source='madre.nombre',read_only=True)
    class Meta:
        model = Usuario
        fields = [
            'id',
            'username',
            'password', #
            #'first_name',
            #'last_name',
            #'email',
            'rol',
            'personal',
            'personal_nombre', #
            'madre',
            'madre_nombre', #
            'is_active',
            'date_joined', #
        ]
        read_only_fields = ['id', 'date_joined',  ]

    def validate(self, attrs):
        rol = attrs.get('rol', getattr(self.instance, 'rol', None))
        personal = attrs.get('personal',getattr(self.instance, 'personal', None))
        madre = attrs.get('madre', getattr(self.instance, 'madre', None))
        if rol == Usuario.Rol.FAMILIAR:
            if madre is None or personal is not None:
                raise serializers.ValidationError({
                    'madre':
                    'Un usuario Familiar debe estar asociado a una madre y no debe estar asociado a un personal de salud.'
                })
        if rol in [Usuario.Rol.PERSONAL_SALUD, Usuario.Rol.SUPERVISOR]:
            if personal is None or madre is not None:
                raise serializers.ValidationError({
                    'personal':
                    'Este usuario debe estar asociado a personal de salud y no debe estar asociado a un familiar.'
                })
        return attrs

    def create(self, validated_data):
        password = validated_data.pop('password')
        usuario = Usuario(**validated_data)
        usuario.set_password(password)
        usuario.save()
        return usuario

    def update(self,instance ,validated_data):
        password = validated_data.pop('password', None)
        instance = super().update(instance, validated_data)
        if password is not None: 
            instance.set_password(password)
        instance.save() 
        return instance

    def validate_password(self, value):
        validate_password(value)
        return value