"""BootStrap 表单样式混入类（第22章）。

统一给表单字段加上 bootstrap 的 form-control 样式和 placeholder；
文件上传类字段不能套 form-control，通过 bootstrap_exclude_fields 排除。
"""
from django import forms


class BootStrap:
    bootstrap_exclude_fields = []

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if name in self.bootstrap_exclude_fields:
                continue
            if field.widget.attrs:
                field.widget.attrs["class"] = "form-control"
                field.widget.attrs["placeholder"] = field.label
            else:
                field.widget.attrs = {
                    "class": "form-control",
                    "placeholder": field.label
                }


class BootStrapForm(BootStrap, forms.Form):
    pass


class BootStrapModelForm(BootStrap, forms.ModelForm):
    pass
