from django import forms
from main.models import Partner, Brand, News, Category, Product, ProductImage

class PartnerForm(forms.ModelForm):
    class Meta:
        model = Partner
        fields = ['nom', 'site_web', 'logo', 'description', 'ordre', 'est_actif']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add Bootstrap classes to form fields
        for field_name, field in self.fields.items():
            if field_name == 'logo':
                field.widget.attrs.update({'class': 'form-control'})
            elif field_name == 'description':
                field.widget.attrs.update({'class': 'form-control', 'rows': 3})
            elif field_name == 'est_actif':
                field.widget.attrs.update({'class': 'form-check-input'})
            else:
                field.widget.attrs.update({'class': 'form-control'})


class NewsForm(forms.ModelForm):
    class Meta:
        model = News
        fields = ['titre', 'description', 'description_courte', 'image', 'date_publication', 'ordre', 'est_actif']
        widgets = {
            'date_publication': forms.DateTimeInput(attrs={'type': 'datetime-local'}, format='%Y-%m-%dT%H:%M'),
        }
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add Bootstrap classes to form fields
        for field_name, field in self.fields.items():
            if field_name == 'image':
                field.widget.attrs.update({'class': 'form-control'})
            elif field_name == 'description':
                field.widget.attrs.update({'class': 'form-control', 'rows': 4})
            elif field_name == 'description_courte':
                field.widget.attrs.update({'class': 'form-control', 'rows': 2})
            elif field_name == 'date_publication':
                field.widget.attrs.update({'class': 'form-control'})
            elif field_name == 'est_actif':
                field.widget.attrs.update({'class': 'form-check-input'})
            else:
                field.widget.attrs.update({'class': 'form-control'})


class BrandForm(forms.ModelForm):
    class Meta:
        model = Brand
        fields = ['nom', 'site_web', 'logo', 'description', 'ordre', 'est_actif']
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add Bootstrap classes to form fields
        for field_name, field in self.fields.items():
            if field_name == 'logo':
                field.widget.attrs.update({'class': 'form-control'})
            elif field_name == 'description':
                field.widget.attrs.update({'class': 'form-control', 'rows': 3})
            elif field_name == 'est_actif':
                field.widget.attrs.update({'class': 'form-check-input'})
            else:
                field.widget.attrs.update({'class': 'form-control'})


class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['nom', 'description', 'image', 'ordre', 'est_actif']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
        }
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add Bootstrap classes to form fields
        for field_name, field in self.fields.items():
            if field_name == 'image':
                field.widget.attrs.update({'class': 'form-control'})
            elif field_name == 'description':
                field.widget.attrs.update({'class': 'form-control', 'rows': 3})
            elif field_name == 'est_actif':
                field.widget.attrs.update({'class': 'form-check-input'})
            else:
                field.widget.attrs.update({'class': 'form-control'})


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['nom', 'description', 'description_courte', 'prix', 'image_principale', 
                 'categorie', 'stock', 'reference', 'est_en_promotion', 'prix_promotionnel', 
                 'est_actif', 'ordre']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 6, 'class': 'form-control'}),
            'description_courte': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
        }
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Add Bootstrap classes to form fields
        for field_name, field in self.fields.items():
            if field_name == 'image_principale':
                field.widget.attrs.update({'class': 'form-control'})
            elif field_name == 'description':
                field.widget.attrs.update({'class': 'form-control', 'rows': 4})
            elif field_name == 'description_courte':
                field.widget.attrs.update({'class': 'form-control', 'rows': 2})
            elif field_name == 'prix' or field_name == 'prix_promotionnel':
                field.widget.attrs.update({'class': 'form-control', 'step': '0.01'})
            elif field_name == 'stock':
                field.widget.attrs.update({'class': 'form-control', 'min': '0'})
            elif field_name == 'categorie':
                field.widget.attrs.update({'class': 'form-select'})
            elif field_name == 'est_en_promotion' or field_name == 'est_actif':
                field.widget.attrs.update({'class': 'form-check-input'})
            elif field_name == 'reference':
                field.widget.attrs.update({'class': 'form-control'})
                field.required = False  # Rendre la référence optionnelle
            else:
                field.widget.attrs.update({'class': 'form-control'})
        
        # Rendre prix_promotionnel requis si est_en_promotion est coché
        self.fields['prix_promotionnel'].required = False
        
        # Rendre reference optionnel
        self.fields['reference'].required = False
    
    def clean_reference(self):
        reference = self.cleaned_data.get('reference')
        if reference:
            # Vérifier l'unicité seulement si une référence est fournie
            if Product.objects.filter(reference=reference).exclude(pk=self.instance.pk).exists():
                raise forms.ValidationError("Cette référence existe déjà.")
        return reference
    
    def clean(self):
        cleaned_data = super().clean()
        est_en_promotion = cleaned_data.get('est_en_promotion')
        prix_promotionnel = cleaned_data.get('prix_promotionnel')
        
        if est_en_promotion and not prix_promotionnel:
            raise forms.ValidationError("Le prix promotionnel est requis si le produit est en promotion.")
        
        if est_en_promotion and prix_promotionnel:
            prix = cleaned_data.get('prix')
            if prix and prix_promotionnel >= prix:
                raise forms.ValidationError("Le prix promotionnel doit être inférieur au prix normal.")
        
        return cleaned_data