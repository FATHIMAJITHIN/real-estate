from  django import forms
from .models import Property 
 
            


class PropertyForm(forms.ModelForm):
    class Meta:
        model = Property
        fields = ('__all__')

        widgets = { 
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter property title'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'price': forms.NumberInput(attrs={'class': 'form-control'}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
            'image': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            

    
    
        }   
   