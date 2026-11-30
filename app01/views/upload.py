"""文件上传视图（第20章）：原始方式、Form 方式、ModelForm 方式、头像预览。"""
import os

from django import forms
from django.conf import settings
from django.http import HttpResponse
from django.shortcuts import render

from app01 import models
from app01.utils.bootstrap import BootStrapForm, BootStrapModelForm


def upload_list(request):
    if request.method == "GET":
        return render(request, 'upload_list.html')

    file_object = request.FILES.get("avatar")
    if not file_object:
        return HttpResponse("请先选择文件")

    # 原始方式：分块写入，避免大文件一次性读进内存
    f = open(file_object.name, mode='wb')
    for chunk in file_object.chunks():
        f.write(chunk)
    f.close()

    return HttpResponse("上传成功")


class UpForm(BootStrapForm):
    bootstrap_exclude_fields = ['img']

    name = forms.CharField(label="姓名")
    age = forms.IntegerField(label="年龄")
    img = forms.FileField(label="头像")


def upload_form(request):
    title = "Form上传"
    if request.method == "GET":
        form = UpForm()
        return render(request, 'upload_form.html', {"form": form, "title": title})

    form = UpForm(data=request.POST, files=request.FILES)
    if form.is_valid():
        image_object = form.cleaned_data.get("img")

        # 文件写到 media/boss/，与数据库中保存的相对路径保持一致
        boss_dir = os.path.join(settings.MEDIA_ROOT, "boss")
        if not os.path.exists(boss_dir):
            os.makedirs(boss_dir)

        media_path = os.path.join(boss_dir, image_object.name)
        with open(media_path, mode='wb') as f:
            for chunk in image_object.chunks():
                f.write(chunk)

        models.Boss.objects.create(
            name=form.cleaned_data['name'],
            age=form.cleaned_data['age'],
            img="boss/" + image_object.name,
        )
        return HttpResponse("上传成功")
    return render(request, 'upload_form.html', {"form": form, "title": title})


class UpModelForm(BootStrapModelForm):
    bootstrap_exclude_fields = ['img']

    class Meta:
        model = models.City
        fields = "__all__"


def upload_modal_form(request):
    """ 上传文件和数据（modelForm）"""
    title = "ModelForm上传文件"
    if request.method == "GET":
        form = UpModelForm()
        return render(request, 'upload_form.html', {"form": form, 'title': title})

    form = UpModelForm(data=request.POST, files=request.FILES)
    if form.is_valid():
        form.save()      # 文件自动保存到 upload_to 目录，路径写入数据库
        return HttpResponse("成功")
    return render(request, 'upload_form.html', {"form": form, 'title': title})


class XXModelForm(BootStrapModelForm):
    class Meta:
        model = models.XX
        fields = "__all__"


def tt(request):
    if request.method == "GET":
        form = XXModelForm()
        return render(request, 'tt.html', {"form": form})

    form = XXModelForm(data=request.POST, files=request.FILES)
    if form.is_valid():
        form.save()
    return render(request, 'tt.html', {"form": form})
