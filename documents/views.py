from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.http import Http404
from django.shortcuts import render

from .models import Document


@login_required
def liste(request):
    recherche = request.GET.get("q", "").strip()
    categorie = request.GET.get("categorie", "")
    etat = request.GET.get("etat", "")

    documents = Document.objects.all()
    if recherche:
        documents = documents.filter(
            Q(doc_id__icontains=recherche)
            | Q(titre__icontains=recherche)
            | Q(cas_couverts__icontains=recherche)
        )
    if categorie:
        documents = documents.filter(categorie=categorie)
    if etat:
        documents = documents.filter(etat_indexation=etat)

    categories = (
        Document.objects.exclude(categorie="")
        .order_by("categorie")
        .values_list("categorie", flat=True)
        .distinct()
    )

    return render(request, "documents/liste.html", {
        "documents": documents,
        "recherche": recherche,
        "categorie": categorie,
        "etat": etat,
        "categories": categories,
        "etats": Document.Indexation.choices,
    })


@login_required
def detail(request, pk):
    try:
        document = Document.objects.get(pk=pk)
    except Document.DoesNotExist:
        raise Http404
    return render(request, "documents/detail.html", {"document": document})
