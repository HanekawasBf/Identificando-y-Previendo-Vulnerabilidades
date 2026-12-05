from django.test import TestCase
from django.urls import reverse


class PruebasSeguridad(TestCase):
    fixtures = ['libros.json']

    def buscar(self, q):
        return self.client.get(reverse('buscar'), {'q': q})

    def test_entrada_valida(self):
        r = self.buscar('Rayuela')
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, 'Julio Cortázar')

    def test_entrada_invalida_vacia(self):
        r = self.buscar('')
        self.assertContains(r, 'Escribe un título para buscar.')

    def test_entrada_invalida_larga(self):
        r = self.buscar('a' * 51)
        self.assertContains(r, 'no puede superar 50 caracteres')

    def test_con_coincidencias_y_puntuacion(self):
        r = self.buscar("O'Reilly")
        self.assertContains(r, 'Python')

    def test_sin_coincidencias(self):
        r = self.buscar('Inexistente')
        self.assertContains(r, 'No se encontraron coincidencias.')

    def test_validacion_rechaza_caracteres_raros(self):
        r = self.buscar("' OR '1'='1")
        self.assertContains(r, 'caracteres no permitidos')

    def test_parametrizacion_sin_validacion(self):
        # Se salta la validación para probar solo la consulta parametrizada:
        # la cadena maliciosa se trata como texto a buscar, no como SQL
        from .views import buscar_libros
        self.assertEqual(buscar_libros("' OR '1'='1"), [])
        self.assertEqual(buscar_libros("'; DROP TABLE catalogo_libro; --"), [])
        self.assertEqual(len(buscar_libros('Rayuela')), 1)

    def test_escapado_html(self):
        r = self.buscar('<b>&')
        self.assertContains(r, '&lt;b&gt;&amp;')
        self.assertNotContains(r, '<strong><b>')
