from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from .models import Photo


def serialize_photo(photo):
    return {
        "id": photo.id,
        "title": photo.title,
        "description": photo.description,
        "camera_model": photo.camera_model,
        "photo_date": photo.photo_date.isoformat(),
        "image_filename": photo.image_filename,
        "is_featured": photo.is_featured,
    }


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


def lab1_api_items(request):
    if request.method != "GET":
        return JsonResponse({"error": "Niedozwolona metoda HTTP."}, status=405)

    photos = Photo.objects.all().order_by('-photo_date', '-id')

    featured_param = request.GET.get('featured')
    if featured_param is not None and featured_param != "":
        val = featured_param.strip().lower()
        if val in ("true", "1", "yes"):
            photos = photos.filter(is_featured=True)
        elif val in ("false", "0", "no"):
            photos = photos.filter(is_featured=False)
        else:
            return JsonResponse(
                {"error": "Niepoprawna wartość parametru 'featured' (użyj true lub false)."},
                status=400,
            )

    camera_param = request.GET.get('camera')
    if camera_param and camera_param.strip():
        photos = photos.filter(camera_model__icontains=camera_param.strip())

    items = [serialize_photo(photo) for photo in photos]
    return JsonResponse({"items": items, "count": len(items)}, status=200)
