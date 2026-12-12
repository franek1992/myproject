from django.shortcuts import get_object_or_404, render
from .models import Photo


def lab1_home(request):
    context = {
        "hobby_name": "Moja pasja: Fotografowanie",
        "description": "Tutaj dzielę się moimi ulubionymi kadrami, technikami oraz sprzętem, którego używam do uwieczniania chwil."
    }
    return render(request, 'LAB1_hobby/home.html', context)


def lab1_about(request):
    context = {
        "hobby_name": "O moim hobby",
        "description": "Fotografia to dla mnie sposób na zatrzymanie czasu i pokazywanie świata własnymi oczami."
    }
    return render(request, 'LAB1_hobby/about.html', context)


def lab1_gallery(request):
    only_featured = request.GET.get('featured') == '1'
    if only_featured:
        photos = Photo.objects.filter(is_featured=True).order_by('-photo_date', '-id')
    else:
        photos = Photo.objects.all().order_by('-photo_date', '-id')

    total_count = Photo.objects.count()
    featured_count = Photo.objects.filter(is_featured=True).count()

    context = {
        "title": "Moja Galeria",
        "photos": photos,
        "only_featured": only_featured,
        "total_count": total_count,
        "featured_count": featured_count,
    }
    return render(request, 'LAB1_hobby/gallery.html', context)


def lab1_photo_detail(request, photo_id):
    photo = get_object_or_404(Photo, pk=photo_id)
    return render(request, 'LAB1_hobby/photo_detail.html', {"photo": photo})