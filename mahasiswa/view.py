from django.shortcuts import render
from .forms import MahasiswaForm
def input_mahasiswa(request):
    if request.method == 'POST':
        form = MahasiswaForm(request.POST)
        if form.is_valid():
            # Proses data di sini
            return render(request, 'mahasiswa/sukses.html', {'data': form.cleaned_data})
    else:
        form = MahasiswaForm()
    return render(request, 'mahasiswa/input.html', {'form': form})
