from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Mahasiswa
from .forms import MahasiswaForm
from django.contrib.auth.decorators import login_required

@login_required(login_url='/mahasiswa/input')
def input_mahasiswa(request):
    pesan = ""
    if request.method == 'POST':
        form = MahasiswaForm(request.POST)
        if form.is_valid():
            Mahasiswa.objects.create(
                nama=form.cleaned_data['nama'],
                npm=form.cleaned_data['npm'],
                email=form.cleaned_data['email']
            )
            pesan = "Data berhasil tersimpan"
            form = MahasiswaForm()  # reset form setelah submit
    else:
        form = MahasiswaForm()
    semua_mahasiswa = Mahasiswa.objects.all()
    return render(request, 'mahasiswa/input.html', {
        'form': form,
        'pesan': pesan,
        'semua_mahasiswa': semua_mahasiswa
    })

@login_required(login_url='/mahasiswa/input')
def edit_mahasiswa(request, pk):
    mhs = get_object_or_404(Mahasiswa, pk=pk)
    if request.method == 'POST':
        form = MahasiswaForm(request.POST, instance=mhs)
        if form.is_valid():
            form.save()
            messages.success(request, 'Data mahasiswa berhasil diperbarui.')
            return redirect('mahasiswa:input_mahasiswa')  # <-- redirect ke input_mahasiswa
    else:
        form = MahasiswaForm(instance=mhs)
    return render(request, 'mahasiswa/edit.html', {'form': form, 'mhs': mhs})


@login_required(login_url='/mahasiswa/input')
def delete_mahasiswa(request, pk):
    mhs = get_object_or_404(Mahasiswa, pk=pk)
    if request.method == 'POST':
        mhs.delete()
        messages.success(request, 'Data mahasiswa berhasil dihapus.')
        return redirect('mahasiswa:input_mahasiswa')  # <-- juga redirect ke input_mahasiswa
    return render(request, 'mahasiswa/confirm_delete.html', {'mhs': mhs})
