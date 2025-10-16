from django.shortcuts import render
from django.views.generic import TemplateView

class HomeView(TemplateView):
    template_name = 'home/index.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Dados adicionais para o template
        context['featured_services'] = [
            {
                'title': 'Desenvolvimento Django',
                'description': 'Soluções web robustas e escaláveis',
                'icon': 'bi-code-slash'
            },
            {
                'title': 'Design Responsivo', 
                'description': 'Interfaces adaptáveis a todos os dispositivos',
                'icon': 'bi-phone'
            },
            {
                'title': 'Performance',
                'description': 'Otimização e velocidade em primeiro lugar',
                'icon': 'bi-speedometer2'
            },
            {
                'title': 'Suporte',
                'description': 'Atendimento especializado e contínuo',
                'icon': 'bi-headset'
            }
        ]
        return context

def about_view(request):
    return render(request, 'home/about.html', {'title': 'Sobre Nós'})