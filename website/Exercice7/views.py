from django.shortcuts import render
from .generateur import lancer_des, test, simulation

PROBABILITE_THEORIQUE = 6 / 36

def accueil(request):
    return render(request, 'accueil.html')

def game(request):
    context = {
        'prob_theorique': round(PROBABILITE_THEORIQUE, 4),
        'resultats': None,
        'simulations': None,
    }

    if request.method == 'POST':
        lancers = []
        for _ in range(10):
            d1, d2 = lancer_des()
            egal = test(d1, d2)
            lancers.append({'de1': d1, 'de2': d2, 'egal': egal})

        valeurs_n = [1, 10, 20, 100, 1000, 5000, 10000, 100000]
        sims = []
        for n in valeurs_n:
            prob = simulation(n)
            ecart = abs(prob - PROBABILITE_THEORIQUE)
            sims.append({'n': n, 'probabilite': round(prob, 4), 'ecart': round(ecart, 4)})

        context['resultats'] = lancers
        context['simulations'] = sims

    return render(request, 'game.html', context)

def cours(request):
    return render(request, 'cours.html')