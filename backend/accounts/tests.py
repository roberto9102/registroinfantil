from django.test import TestCase
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Usuario
from vacunacion.models import Localidad,PersonalSalud,Madre

class UsuarioTests(APITestCase):
    def setUp(self):
        self.localidad = Localidad.objects.create(
            nombre="Localidad de prueba",
            municipio="Flores",
            departamento="Petén"
        )

        self.localidad2 = Localidad.objects.create(
                    nombre="Localidad de prueba",
                    municipio="Poptun",
                    departamento="Petén"
                )

        self.familiar = Madre.objects.create(
            nombre="Maria Antonieta",
            cui="1234567890",
            fecha_nacimiento="2000-02-23",
            telefono="12345678",
            localidad=self.localidad
        )

        self.familiar2 = Madre.objects.create(
            nombre="Maria Antonieta",
            cui="2134562113",
            fecha_nacimiento="2000-02-23",
            telefono="12345678",
            localidad=self.localidad
        )

        self.familiar3 = Madre.objects.create(
            nombre="Maria Antonieta",
            cui="7823783",
            fecha_nacimiento="2000-02-23",
            telefono="12345678",
            localidad=self.localidad
        )

        self.familiar4 = Madre.objects.create(
            nombre="Maria Antonieta",
            cui="79783782812",
            fecha_nacimiento="2000-02-23",
            telefono="12345678",
            localidad=self.localidad
        )

        self.familiar5 = Madre.objects.create(
            nombre="Maria ",
            cui="90128712",
            fecha_nacimiento="2000-02-23",
            telefono="12345678",
            localidad=self.localidad2
        )

        self.personal = PersonalSalud.objects.create(
            nombre="Supervisor de prueba",
            profesion=PersonalSalud.Profesion.MEDICO,
            localidad=self.localidad
        )

        self.personal2 = PersonalSalud.objects.create(
            nombre="Maria Carla",
            profesion=PersonalSalud.Profesion.MEDICO,
            localidad=self.localidad
        )

        self.personal3 = PersonalSalud.objects.create(
            nombre="Maria Carla",
            profesion=PersonalSalud.Profesion.MEDICO,
            localidad=self.localidad2
        )

        self.personalsupervisor = PersonalSalud.objects.create(
            nombre="Christofer",
            profesion=PersonalSalud.Profesion.MEDICO,
            localidad=self.localidad2
        )

        self.personalsupervisor2 = PersonalSalud.objects.create(
            nombre="Christofer",
            profesion=PersonalSalud.Profesion.MEDICO,
            localidad=self.localidad2
        )

        self.usuario_supervisor = Usuario.objects.create_user(
            username="supervisor_test",
            password="Prueba4335123SLocal123!",
            rol=Usuario.Rol.SUPERVISOR
        )

        self.usuario_personal = Usuario.objects.create_user(
            username="personal_test",
            password="Prueba1512315625Local1",
            rol=Usuario.Rol.PERSONAL_SALUD,
            personal=self.personal
        )

        self.usuario_personal2 = Usuario.objects.create_user(
            username="personal_test2",
            password="Prue123243baLocal123!",
            rol=Usuario.Rol.PERSONAL_SALUD,
            personal=self.personal3
        )

        self.usuario_familiar = Usuario.objects.create_user(
            username="familiar_test",
            password="Prueba12Loc123121a22l123!",
            rol=Usuario.Rol.FAMILIAR,
            madre=self.familiar
        )

        self.usuario_familiar2 = Usuario.objects.create_user(
            username="familiar_test2",
            password="Prueba1112341Local123!",
            rol=Usuario.Rol.FAMILIAR,
            madre=self.familiar3
        )
    
    def test_supervisor_puede_listar(self):
        self.client.force_authenticate(user=self.usuario_supervisor)
        response = self.client.get(
            '/api/usuarios/',
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertEqual(
            len(response.data),
            Usuario.objects.count()
        )

        self.assertTrue(
            all(
                'password' not in user
                for user in response.data
            )
        )

    def test_personal_no_puede_listar(self):
        self.client.force_authenticate(user=self.usuario_personal)
        response = self.client.get(
            '/api/usuarios/',
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_403_FORBIDDEN
        )

    def test_familiar_no_puede_listar(self):
        self.client.force_authenticate(user=self.usuario_familiar)

        response2 = self.client.get(
            '/api/usuarios/',
            format='json'
        )

        self.assertEqual(
            response2.status_code,
            status.HTTP_403_FORBIDDEN
        )

    def test_supervisor_puede_crear_solo_si_coincide_rol_con_persona(self):
        self.client.force_authenticate(user=self.usuario_supervisor)

        datos = {            
            'username' : 'familiar76543',
            'password' : 'fd18adc2491',
            'rol' : Usuario.Rol.FAMILIAR,
            'madre' : self.familiar5.id,
            'is_active' : True
        }

        datos2 = {            
            'username' : 'personal654345',
            'password' : 'fd18adc2492',
            'rol' : Usuario.Rol.FAMILIAR,
            'personal' : self.personal2.id,
            'is_active' : True
        }

        datos3 = {            
            'username' : 'personla23456',
            'password' : 'fd18adc2493',
            'rol' : Usuario.Rol.PERSONAL_SALUD,
            'madre' : self.familiar4.id,
            'is_active' : True
        }

        response = self.client.post(
            '/api/usuarios/',
            datos,
            format='json'
        )

        response2 = self.client.post(
            '/api/usuarios/',
            datos2,
            format='json'
        )

        response3 = self.client.post(
            '/api/usuarios/',
            datos3,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(
            response2.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertEqual(
            response3.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    def test_supervisor_puede_actualizar(self):
        self.client.force_authenticate(user=self.usuario_supervisor)

        response = self.client.patch(
            f'/api/usuarios/{self.usuario_familiar.id}/',
            {
                'password' : "contradeprueba133"
            },
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.usuario_familiar.refresh_from_db()

        self.assertTrue(
            self.usuario_familiar.check_password('contradeprueba133')
        )

        self.assertFalse(
            self.usuario_familiar.check_password('Prueba12Loc123121a22l123!')
        )

    def test_supervisor_puede_eliminar(self):
        self.client.force_authenticate(user=self.usuario_supervisor)

        response = self.client.delete(
            f'/api/usuarios/{self.usuario_familiar2.id}/',
            format='json'
        )

        response2 = self.client.delete(
            f'/api/usuarios/{self.usuario_personal2.id}/',
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_204_NO_CONTENT
        )

        self.assertEqual(
            response2.status_code,
            status.HTTP_204_NO_CONTENT
        )

        self.assertFalse(
            Usuario.objects.filter(id=self.usuario_personal2.id).exists() or Usuario.objects.filter(id=self.usuario_familiar2.id).exists()
        )

    def test_supervisor_no_puede_crear_si_ya_se_uso_el_username(self):
        self.client.force_authenticate(user=self.usuario_supervisor)

        datos = {            
            'username' : 'familiar_test',
            'password' : 'fd18adc249',
            'rol' : Usuario.Rol.FAMILIAR,
            'madre' : self.familiar4.id,
            'is_active' : True
        }

        response = self.client.post(
            '/api/usuarios/',
            datos,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    def test_supervisor_no_puede_crear_2_usuarios_con_mismo_objeto(self):
        self.client.force_authenticate(user=self.usuario_supervisor)

        datos = {            
            'username' : 'familiar_test76',
            'password' : 'fd18adc2476679',
            'rol' : Usuario.Rol.FAMILIAR,
            'madre' : self.familiar2.id,
            'is_active' : True
        }

        datos2 = {            
            'username' : 'familiar_test67',
            'password' : 'fd18adc249099',
            'rol' : Usuario.Rol.FAMILIAR,
            'madre' : self.familiar2.id,
            'is_active' : True
        }

        response = self.client.post(
            '/api/usuarios/',
            datos,
            format='json'
        )

        response2 = self.client.post(
            '/api/usuarios/',
            datos2,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(
            response2.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertTrue(
            Usuario.objects.filter(username="familiar_test76").exists()
        )
        self.assertFalse(
            Usuario.objects.filter(username="familiar_test67").exists()
        )

    def test_supervisor_no_puede_crear_sin_objeto(self):
        self.client.force_authenticate(user=self.usuario_supervisor)

        datos = {            
            'username' : 'familiar_test767',
            'password' : 'fd18adc2476679',
            'rol' : Usuario.Rol.FAMILIAR,
            'is_active' : True
        }

        datos2 = {            
            'username' : 'familiar_test676',
            'password' : 'fd18adc249099',
            'rol' : Usuario.Rol.PERSONAL_SALUD,
            'is_active' : True
        }

        datos3 = {            
            'username' : 'supervisor_test676',
            'password' : 'fd18adc249099',
            'rol' : Usuario.Rol.SUPERVISOR,
            'is_active' : True
        }

        response = self.client.post(
            '/api/usuarios/',
            datos,
            format='json'
        )

        response2 = self.client.post(
            '/api/usuarios/',
            datos2,
            format='json'
        )

        response3 = self.client.post(
            '/api/usuarios/',
            datos3,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertEqual(
            response2.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertEqual(
            response3.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertFalse(
            Usuario.objects.filter(username="familiar_test767").exists()
        )

        self.assertFalse(
            Usuario.objects.filter(username="familiar_test676").exists()
        )
        self.assertFalse(
            Usuario.objects.filter(username="supervisor_test676").exists()
        )
    
    def test_supervisor_actualizar_sin_contrasena_mantiene_la_misma(self):
        self.client.force_authenticate(user=self.usuario_supervisor)

        response = self.client.patch(
            f'/api/usuarios/{self.usuario_familiar2.id}/',
            {
                'username' : 'username_test67'
            },
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.usuario_familiar2.refresh_from_db()

        self.assertTrue(
            self.usuario_familiar2.check_password('Prueba1112341Local123!')
        )

        self.assertTrue(
            self.usuario_familiar2.username == 'username_test67'
        )

    def test_supervisor_puede_crear(self):
        self.client.force_authenticate(user=self.usuario_supervisor)

        datos = {            
            'username' : 'faamiliar',
            'password' : 'fd18adc2491',
            'rol' : Usuario.Rol.FAMILIAR,
            'madre' : self.familiar2.id,
            'is_active' : True
        }

        datos2 = {            
            'username' : 'perrsonall',
            'password' : 'fd18adc2492',
            'rol' : Usuario.Rol.SUPERVISOR,
            'personal' : self.personalsupervisor.id,
            'is_active' : True
        }

        datos3 = {            
            'username' : 'personlaal',
            'password' : 'fd18adc2493',
            'rol' : Usuario.Rol.PERSONAL_SALUD,
            'personal' : self.personal2.id,
            'is_active' : True
        }

        response = self.client.post(
            '/api/usuarios/',
            datos,
            format='json'
        )

        response2 = self.client.post(
            '/api/usuarios/',
            datos2,
            format='json'
        )

        response3 = self.client.post(
            '/api/usuarios/',
            datos3,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(
            response2.status_code,
            status.HTTP_201_CREATED
        )

        self.assertEqual(
            response3.status_code,
            status.HTTP_201_CREATED
        )

    def test_supervisor_no_puede_crear_contresena_debil(self):
        self.client.force_authenticate(user=self.usuario_supervisor)

        datos = {            
            'username' : 'empanadamisterapasito',
            'password' : '1234',
            'rol' : Usuario.Rol.SUPERVISOR,
            'personal' : self.personalsupervisor2.id,
            'is_active' : True
        }

        response = self.client.post(
            '/api/usuarios/',
            datos,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    def test_supervisor_no_puede_crear_con_objeto_que_tiene_usuario(self):
        self.client.force_authenticate(user=self.usuario_supervisor)

        datos = {            
            'username' : 'empanadamisterapasitohehe',
            'password' : 'contrasenadeprueba1234567',
            'rol' : Usuario.Rol.FAMILIAR,
            'madre' : self.familiar.id,
            'is_active' : True
        }

        response = self.client.post(
            f'/api/usuarios/',
            datos,
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    def test_supervisor_no_puede_actualizar_rol_sin_actualizar_objeto(self):
        self.client.force_authenticate(user=self.usuario_supervisor)

        response = self.client.patch(
            f'/api/usuarios/{self.usuario_familiar2.id}/',
            {
                'rol' : Usuario.Rol.PERSONAL_SALUD
            },
            format='json'
        )

        response2 = self.client.patch(
            f'/api/usuarios/{self.usuario_personal2.id}/',
            {
                'rol' : Usuario.Rol.FAMILIAR
            },
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_400_BAD_REQUEST
        )

        self.assertEqual(
            response2.status_code,
            status.HTTP_400_BAD_REQUEST
        )

    def test_personal_no_puede_modificar_ni_crear_usuarios(self):
        self.client.force_authenticate(user=self.usuario_personal)

        post_resp = self.client.post(
            '/api/usuarios/',
            {
                'username': 'nuevo_user_fail',
                'password': 'PasswordValida123!',
                'rol': Usuario.Rol.FAMILIAR,
                'madre': self.familiar5.id,
            },
            format='json'
        )

        patch_resp = self.client.patch(
            f'/api/usuarios/{self.usuario_familiar.id}/',
            {'username': 'hackeado'},
            format='json'
        )
        
        delete_resp = self.client.delete(
            f'/api/usuarios/{self.usuario_familiar.id}/',
            format='json'
        )

        self.assertEqual(post_resp.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(patch_resp.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(delete_resp.status_code, status.HTTP_403_FORBIDDEN)
        
class JWTTests(APITestCase):
    def setUp(self):
        self.password = 'Prueba4335123SLocal123!'

        self.localidad = Localidad.objects.create(
            nombre="Localidad de prueba",
            municipio="Flores",
            departamento="Petén"
        )

        self.supervisor = PersonalSalud.objects.create(
            nombre="Christofer",
            profesion=PersonalSalud.Profesion.MEDICO,
            localidad=self.localidad       
        )

        self.usuario_supervisor = Usuario.objects.create_user(
            username='supervisor_test1234',
            rol=Usuario.Rol.SUPERVISOR,
            password=self.password,
            personal = self.supervisor,
            is_active=True
        )

        self.localidad2 = Localidad.objects.create(
                    nombre="Localidad de prueba",
                    municipio="Poptun",
                    departamento="Petén"
                )

        self.personal = PersonalSalud.objects.create(
            nombre="Maria Carla",
            profesion=PersonalSalud.Profesion.MEDICO,
            localidad=self.localidad
        )

        self.personal2 = PersonalSalud.objects.create(
            nombre="Carla",
            profesion=PersonalSalud.Profesion.MEDICO,
            localidad=self.localidad2
        )

        self.familiar = Madre.objects.create(
            nombre="Maria Antonieta",
            cui="1234567890",
            fecha_nacimiento="2000-02-23",
            telefono="12345678",
            localidad=self.localidad
        )

        self.familiar2 = Madre.objects.create(
            nombre="Maria Antonieta",
            cui="12345678901",
            fecha_nacimiento="2000-02-23",
            telefono="12345678",
            localidad=self.localidad2
        )

        self.usuario_personal = Usuario.objects.create_user(
            username="personal_test",
            password=self.password,
            rol=Usuario.Rol.PERSONAL_SALUD,
            personal=self.personal,
            is_active=True
        )

        self.usuario_familiar = Usuario.objects.create_user(
            username="familiar_test",
            password=self.password,
            rol=Usuario.Rol.FAMILIAR,
            madre=self.familiar,
            is_active=True
        )    
        self.usuario_personal2 = Usuario.objects.create_user(
            username="personal_test2",
            password=self.password,
            rol=Usuario.Rol.PERSONAL_SALUD,
            personal=self.personal2,
            is_active=False
        )

        self.usuario_familiar2 = Usuario.objects.create_user(
            username="familiar_test2",
            password=self.password,
            rol=Usuario.Rol.FAMILIAR,
            madre=self.familiar2,
            is_active=False
        )    
        
    def test_jwt(self):
        response = self.client.post(
            '/api/token/',
            {
                'username': self.usuario_supervisor.username,
                'password': self.password
            },
            format='json'
        )

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        self.assertIn('access', response.data)
        self.assertIn('refresh', response.data)

    def test_token_sirve_para_entrar_a_un_endpoint_protegido_rol_supervisor(self):
        login = self.client.post(
            '/api/token/',
            {'username': self.usuario_supervisor.username, 'password': self.password},
            format='json',
        )
        access = login.data['access']

        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {access}')
        response = self.client.get('/api/usuarios/')

        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_token_sirve_para_entrar_a_un_endpoint_protegido_rol_familiar(self):
        login = self.client.post(
            '/api/token/',
            {'username': self.usuario_familiar.username, 'password': self.password},
            format='json',
        )
        access = login.data['access']

        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {access}')
        response = self.client.get('/api/usuarios/')

        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {access}')
        response2 = self.client.get('/api/ninos/')

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(response2.status_code, status.HTTP_200_OK)
    
    def test_token_sirve_para_entrar_a_un_endpoint_protegido_rol_personal(self):
        login = self.client.post(
            '/api/token/',
            {'username': self.usuario_personal.username, 'password': self.password},
            format='json',
        )
        access = login.data['access']

        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {access}')
        response = self.client.get('/api/usuarios/')

        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {access}')
        response2 = self.client.get('/api/vacunas/')

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertEqual(response2.status_code, status.HTTP_200_OK)

    def test_usuario_inactivo_no_tiene_acceso_personal(self):
        login = self.client.post(
            '/api/token/',
            {'username': self.usuario_personal2.username, 'password': self.password},
            format='json',
        )

        self.assertEqual(login.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_usuario_inactivo_no_tiene_acceso_familiar(self):
        login = self.client.post(
            '/api/token/',
            {'username': self.usuario_familiar2.username, 'password': self.password},
            format='json',
        )

        self.assertEqual(login.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_usuario_erroneo(self):
        login = self.client.post(
            '/api/token/',
            {'username': self.usuario_familiar.username, 'password': 'pass34554321word123456765432'},
            format='json',
        )
        self.assertEqual(login.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_client_sin_token_no_tiene_acceso(self):
        login = self.client.post(
            '/api/token/',
            {'username': self.usuario_supervisor.username, 'password': self.password},
            format='json',
        )

        response = self.client.get('/api/usuarios/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_refresh_en_vez_de_access_da_error(self):
        login = self.client.post(
            '/api/token/',
            {'username': self.usuario_supervisor.username, 'password': self.password},
            format='json',
        )
        refresh = login.data['refresh']

        self.client.credentials(HTTP_AUTHORIZATION=f'Bearer {refresh}')
        response = self.client.get('/api/usuarios/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_refresh_token_funciona(self):
        login = self.client.post(
            '/api/token/',
            {
                'username': self.usuario_supervisor.username,
                'password': self.password
            },
            format='json'
        )

        self.assertEqual(login.status_code, status.HTTP_200_OK)

        access = login.data['access']
        refresh = login.data['refresh']

        self.client.credentials(
            HTTP_AUTHORIZATION=f'Bearer {access}'
        )

        response = self.client.get('/api/usuarios/')

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )

        refresh_response = self.client.post(
            '/api/token/refresh/',
            {
                'refresh': refresh
            },
            format='json'
        )

        self.assertEqual(
            refresh_response.status_code,
            status.HTTP_200_OK
        )

        nuevo_access = refresh_response.data['access']

        self.client.credentials(
            HTTP_AUTHORIZATION=f'Bearer {nuevo_access}'
        )

        response = self.client.get('/api/usuarios/')

        self.assertEqual(
            response.status_code,
            status.HTTP_200_OK
        )
