# web/views.py
from django.shortcuts import render, get_object_or_404, redirect
from .forms import SongForm
from music_app.models import Song
from .NetworkHelper import NetworkHelper

def song_list(request):
    songs = Song.objects.all()
    return render(request, 'web/song_list.html', {'songs': songs})

def song_detail(request, pk):
    song = get_object_or_404(Song, pk=pk)
    return render(request, 'web/song_detail.html', {'song': song})

def song_edit(request, pk=None):
    if pk:
        song = get_object_or_404(Song, pk=pk)
    else:
        song = None

    if request.method == "POST":
        form = SongForm(request.POST, instance=song)
        if form.is_valid():
            song = form.save()
            return redirect('song_detail', pk=song.pk)
    else:
        form = SongForm(instance=song)
    
    return render(request, 'web/song_form.html', {'form': form})

def song_delete(request, pk):
    song = get_object_or_404(Song, pk=pk)
    if request.method == "POST":
        song.delete()
        return redirect('song_list')
    return render(request, 'web/song_confirm_delete.html', {'song': song})

# web/views.py
def external_api_view(request):
    helper = NetworkHelper()

# "songs" - це частина URL твого API. 
    # Якщо у тебе в urls.py було router.register(r'music', ...), то тут пиши 'music'
    endpoint = 'songs' 

    # Логіка видалення (якщо натиснули кнопку)
    if request.method == 'POST':
        item_id = request.POST.get('id_to_delete')
        if item_id:
            helper.delete_item(endpoint, item_id)
            return redirect('external_data')

    # Отримання списку
    external_data = helper.get_list(endpoint)
    
    return render(request, 'web/external_data.html', {'data': external_data})