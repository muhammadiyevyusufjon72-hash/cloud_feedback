from django.shortcuts import render, redirect
from .models import Taklif

def bosh_sahifa(request):
    if request.method == 'POST':
        ism = request.POST.get('ism', '').strip()
        guruh = request.POST.get('guruh', '').strip()
        matn = request.POST.get('matn', '').strip()
        if ism and guruh and matn:
            Taklif.objects.create(ism=ism, guruh=guruh, matn=matn)
            return redirect('bosh_sahifa')
    takliflar = Taklif.objects.order_by('-yaratilgan_vaqt')[:10]
    return render(request, 'index.html', {'takliflar': takliflar})
