from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Document


class DocumentsViewsTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.alice = User.objects.create_user("alice", password="motdepasse-alice")
        self.doc = Document.objects.create(
            doc_id="DOC001",
            titre="Résoudre les problèmes de connexion Wi-Fi dans Windows",
            fichier="01_microsoft_wifi.pdf",
            url_source="https://support.microsoft.com/fr-fr/windows/wifi",
            categorie="wifi",
            etat_indexation=Document.Indexation.INDEXE,
        )

    def test_liste_necessite_connexion(self):
        reponse = self.client.get(reverse("documents:liste"))
        self.assertEqual(reponse.status_code, 302)

    def test_liste_affiche_les_documents(self):
        self.client.login(username="alice", password="motdepasse-alice")
        reponse = self.client.get(reverse("documents:liste"))
        self.assertContains(reponse, "DOC001")

    def test_recherche_filtre(self):
        self.client.login(username="alice", password="motdepasse-alice")
        reponse = self.client.get(reverse("documents:liste"), {"q": "introuvable"})
        self.assertNotContains(reponse, "Résoudre les problèmes")
        self.assertContains(reponse, "Aucun document")

    def test_filtre_par_categorie(self):
        self.client.login(username="alice", password="motdepasse-alice")
        reponse = self.client.get(reverse("documents:liste"), {"categorie": "bluetooth"})
        self.assertNotContains(reponse, "Résoudre les problèmes")
        self.assertContains(reponse, "Aucun document")

    def test_detail_affiche_le_document(self):
        self.client.login(username="alice", password="motdepasse-alice")
        reponse = self.client.get(reverse("documents:detail", args=[self.doc.pk]))
        self.assertContains(reponse, "Résoudre les problèmes")

    def test_detail_404_si_absent(self):
        self.client.login(username="alice", password="motdepasse-alice")
        reponse = self.client.get(reverse("documents:detail", args=[9999]))
        self.assertEqual(reponse.status_code, 404)
