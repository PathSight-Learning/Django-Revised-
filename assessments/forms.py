from django import forms

class SingleChoiceQuestion(forms.Form):
    def __init__(self, *, qkey: str, prompt: str, options: list[str], **kwargs):
        super().__init__(**kwargs)
        self.fields[qkey] = forms.ChoiceField(
            label=prompt,
            choices=[(opt, opt) for opt in options],
            widget=forms.RadioSelect,
            required=True,
        )

class MultiMaxTwoQuestion(forms.Form):
    """Checkboxes but enforce max of two selections."""
    def __init__(self, *, qkey: str, prompt: str, options: list[str], **kwargs):
        super().__init__(**kwargs)
        self.qkey = qkey
        self.fields[qkey] = forms.MultipleChoiceField(
            label=prompt,
            choices=[(opt, opt) for opt in options],
            widget=forms.CheckboxSelectMultiple,
            required=True,
        )
    
    def clean(self):
        cleaned = super().clean()
        vals = cleaned.get(self.qkey, [])
        if not (1 <= lens(vals) <= 2):
            raise forms.ValidationError("Please choose 1 or 2 options")
        return cleaned