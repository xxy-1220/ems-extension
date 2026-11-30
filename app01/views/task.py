from django import forms
from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt

from app01 import models
from app01.utils.bootstrap import BootStrapModelForm
from app01.utils.pagination import Pagination


class TaskModelForm(BootStrapModelForm):
    class Meta:
        model = models.Task
        fields = "__all__"
        widgets = {
            "detail": forms.Textarea
        }


# 任务列表（分页展示）
def task_list(request):
    """ 任务列表 """
    # 去数据库获取所有的任务
    queryset = models.Task.objects.all().order_by("-id")
    page_object = Pagination(request, queryset)

    form = TaskModelForm()

    context = {
        "form": form,
        "queryset": page_object.page_queryset,  # 分完页的数据
        "page_string": page_object.html(),      # 生成页码
    }
    return render(request, "task_list.html", context)


# Ajax 请求处理：接收前端偷偷发来的数据，返回 JSON
@csrf_exempt
def task_ajax(request):
    print(request.GET)
    print(request.POST)

    if request.method == "POST":
        receive = request.POST
    else:
        receive = request.GET

    data_dict = {
        "status": True,
        "data": {
            "n1": receive.get("n1", ""),
            "n2": receive.get("n2", ""),
            "name": receive.get("name", ""),
            "age": receive.get("age", ""),
            "email": receive.get("email", ""),
            "intro": receive.get("intro", ""),
        },
    }
    return JsonResponse(data_dict, json_dumps_params={"ensure_ascii": False})


# 表单提交：Ajax 偷偷把任务数据发到后台并保存
@csrf_exempt
def task_add(request):
    level = int(request.POST.get("level") or 3)
    title = request.POST.get("title", "").strip()
    detail = request.POST.get("detail", "").strip()
    owner_id = request.POST.get("owner") or None

    if not title:
        return JsonResponse({"status": False, "error": "标题不能为空"},
                            json_dumps_params={"ensure_ascii": False})

    task = models.Task.objects.create(
        level=level,
        title=title,
        detail=detail,
        owner_id=owner_id,
    )
    data = {
        "id": task.id,
        "level": task.level,
        "level_display": task.get_level_display(),
        "title": task.title,
        "detail": task.detail,
        "owner": task.owner.name if task.owner else "",
        "create_time": task.create_time.strftime("%Y-%m-%d %H:%M:%S"),
    }
    return JsonResponse({"status": True, "data": data},
                        json_dumps_params={"ensure_ascii": False})
