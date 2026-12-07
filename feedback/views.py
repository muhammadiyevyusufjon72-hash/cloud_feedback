from django.shortcuts import render, redirect, get_object_or_404
from .models import Taklif

def bosh_sahifa(request):
    if request.method == 'POST':
        ism = request.POST.get('ism', '').strip()
        guruh = request.POST.get('guruh', '').strip()
        kategoriya = request.POST.get('kategoriya', 'talim')
        matn = request.POST.get('matn', '').strip()
        if ism and guruh and matn:
            Taklif.objects.create(
                ism=ism,
                guruh=guruh,
                kategoriya=kategoriya,
                matn=matn
            )
            return redirect('bosh_sahifa')

    tanlangan_kat = request.GET.get('kat', 'barchasi')
    takliflar = Taklif.objects.order_by('-yaratilgan_vaqt')
    if tanlangan_kat != 'barchasi':
        takliflar = takliflar.filter(kategoriya=tanlangan_kat)

    jami_takliflar = Taklif.objects.count()
    jami_ovozlar = sum(t.likes for t in Taklif.objects.all())

    context = {
        'takliflar': takliflar[:20],
        'tanlangan_kat': tanlangan_kat,
        'jami_takliflar': jami_takliflar,
        'jami_ovozlar': jami_ovozlar,
    }
    return render(request, 'index.html', context)

def like_bosish(request, pk):
    taklif = get_object_or_404(Taklif, pk=pk)
    taklif.likes += 1
    taklif.save()
    return redirect('bosh_sahifa')
