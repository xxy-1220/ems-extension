"""
URL configuration for ems project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.contrib import admin
from django.conf import settings
from django.urls import path, re_path
from django.views.static import serve
from django.views.generic import RedirectView
# 按新目录结构，分别导入各模块的视图
from app01.views import user, depart, pretty, task, order, chart, upload, city
from app01.views import admin as admin_view
from app01.views import account

urlpatterns = [
    # 开发环境下 media 文件访问（放最前面）
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}, name='media'),
    # 打开根地址自动跳转到登录页
    path("", RedirectView.as_view(url="/login/", permanent=False)),
    # 登录 / 注销 / 验证码
    path("login/", account.login),
    path("logout/", account.logout),
    path("captcha/", account.captcha_img),
    # 个人资料
    path("profile/", account.profile),
    # 管理员相关
    path("admin/list/", admin_view.admin_list),
    path("admin/add/", admin_view.admin_add),
    path("admin/edit/<int:nid>/", admin_view.admin_edit),
    path("admin/delete/<int:nid>/", admin_view.admin_delete),
    path("admin/reset/<int:nid>/", admin_view.admin_reset),
    # 用户相关
    path("user/list/", user.user_list, name="user_list"),
    path("user/add/", user.user_add, name="user_add"),
    path("user/edit/<int:nid>/", user.user_edit, name="user_edit"),
    path("user/delete/<int:nid>/", user.user_delete, name="user_delete"),
    path("user/add_modelform/", user.user_add_modelform),
    # 部门相关（保留之前写的）
    path("depart/list/", depart.depart_list),
    path("depart/add/", depart.depart_add),
    path("depart/edit/<int:nid>/", depart.depart_edit),
    path("depart/delete/<int:nid>/", depart.depart_delete),
    # 新增ModelForm新增用户路由
    path("depart/add_modelform/", depart.depart_add_modelform),
    # 靓号相关
    path("pretty/list/", pretty.pretty_list),
    path("pretty/add/", pretty.pretty_add),
    path("pretty/edit/<int:nid>/", pretty.pretty_edit),
    path("pretty/delete/<int:nid>/", pretty.pretty_delete),
    # 任务相关
    path("task/list/", task.task_list),
    path("task/add/", task.task_add),
    path("task/ajax/", task.task_ajax),
    # 部门批量导入（Excel）
    path("depart/multi/", depart.depart_multi),
    # 订单管理
    path('order/list/', order.order_list),
    path('order/add/', order.order_add),
    path('order/delete/', order.order_delete),
    path('order/detail/', order.order_detail),
    path('order/edit/', order.order_edit),
    # 数据统计
    path('chart/list/', chart.chart_list),
    path('chart/bar/', chart.chart_bar),
    path('chart/pie/', chart.chart_pie),
    path('chart/line/', chart.chart_line),
    path('chart/highcharts/', chart.highcharts),
    # 城市列表
    path('city/list/', city.city_list),
    path('city/add/', city.city_add),
    # 上传文件
    path('upload/list/', upload.upload_list),
    path('upload/form/', upload.upload_form),
    path('upload/modal/form/', upload.upload_modal_form),
    # 头像预览
    path('tt/', upload.tt),
]