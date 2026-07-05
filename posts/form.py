from django import forms

class PostForm(forms.Form):
    title = forms.CharField(
        min_length=3, 
        max_length=255,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Заголовок'})
    )
    
    # Валидация на минимум 30 символов здесь: min_length=30
    content = forms.CharField(
        min_length=30, 
        widget=forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Текст поста (минимум 30 символов)'})
    )
    
    # Валидация на рейтинг: не меньше 1 и не больше 10
    rate = forms.IntegerField(
        min_value=1, 
        max_value=10,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Рейтинг от 1 до 10'})
    )
    
    image = forms.ImageField(required=False)

    # Дополнительная проверка заголовка (уже была у тебя)
    def clean_title(self):
        title = self.cleaned_data.get("title")
        if "war" in title.lower():
            raise forms.ValidationError("Использование слова 'war' запрещено!")
        return title