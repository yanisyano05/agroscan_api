from django.shortcuts import redirect
from django.urls import path
from django.contrib import admin
from django.template.response import TemplateResponse
from .models import Disease, DiseaseImage
from .forms import MultipleImageUploadForm
from django.urls import path
from django.shortcuts import redirect
from django.template.response import TemplateResponse
from django.contrib import admin, messages
from .models import Disease, DiseaseImage
from .forms import MultipleImageUploadForm  # À créer

class DiseaseImageInline(admin.TabularInline):  # ou StackedInline si tu préfères
    model = DiseaseImage
    extra = 3
    max_num = 10

@admin.register(Disease)
class DiseaseAdmin(admin.ModelAdmin):
    change_form_template = "admin/disease_change_form.html"
    inlines = [DiseaseImageInline]

    def get_urls(self):
        urls = super().get_urls()
        custom_urls = [
            path('<int:disease_id>/add-images/', self.admin_site.admin_view(self.add_images), name='add-disease-images')
        ]
        return custom_urls + urls

    def add_images(self, request, disease_id):
        try:
            disease = Disease.objects.get(pk=disease_id)
        except Disease.DoesNotExist:
            self.message_user(request, "Cette maladie n'existe pas.", level=messages.ERROR)
            return redirect('..')

        if request.method == 'POST':
            form = MultipleImageUploadForm(request.POST, request.FILES)
            if form.is_valid():
                for f in request.FILES.getlist('images'):
                    DiseaseImage.objects.create(disease=disease, image=f)
                self.message_user(request, "Images ajoutées avec succès.", level=messages.SUCCESS)
                return redirect(f'/admin/disease_app/disease/{disease_id}/change/')
        else:
            form = MultipleImageUploadForm()

        return TemplateResponse(request, "admin/add_images.html", {
            'form': form,
            'disease': disease,
            'opts': self.model._meta,
        })

