from django import forms

class MultipleImageUploadForm(forms.Form):
    images = forms.FileField(widget=forms.ClearableFileInput(), required=True)

    def clean_images(self):
        files = self.files.getlist('images')
        if not files:
            raise forms.ValidationError("Aucun fichier sélectionné.")
        for f in files:
            if f.content_type not in ['image/jpeg', 'image/png']:
                raise forms.ValidationError("Seuls les fichiers JPEG ou PNG sont autorisés.")
        return files
