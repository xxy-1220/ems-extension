from django.http import HttpResponse
from django.shortcuts import render, redirect

from app01 import models
from app01.utils.code import generate_captcha, image_to_bytes
from app01.utils.encrypt import md5


# ========== 验证码图片 ==========
def captcha_img(request):
    """
    生成验证码图片，返回 PNG 二进制
    验证码字符串存到 request.session["captcha"]
    """
    img, code = generate_captcha()
    # 存 session，key 用小写方便后面比对
    request.session["captcha"] = code.lower()
    data = image_to_bytes(img, fmt="PNG")
    return HttpResponse(data, content_type="image/png")


# ========== 登录 ==========
def login(request):
    """
    登录页面 + 登录校验（含验证码）
    """
    if request.method == "GET":
        return render(request, "login.html")

    # POST：校验
    username = request.POST.get("username", "").strip()
    password = request.POST.get("password", "").strip()
    captcha = request.POST.get("captcha", "").strip()

    # 基础校验
    if not username or not password:
        return render(request, "login.html", {"error": "用户名和密码不能为空"})

    # 验证码校验（大小写不敏感）
    real_captcha = request.session.get("captcha", "")
    # 校验完立即清除，防止重放
    request.session.pop("captcha", None)

    if not captcha or captcha.lower() != real_captcha:
        return render(request, "login.html", {"error": "验证码错误"})

    # 密码 md5 加密后去数据库比对
    password_md5 = md5(password)
    row = models.Admin.objects.filter(username=username, password=password_md5).first()

    if row:
        request.session["info"] = {
            "id": row.id,
            "username": row.username,
        }
        return redirect("/admin/list/")

    return render(request, "login.html", {"error": "用户名或密码错误"})


# ========== 注销 ==========
def logout(request):
    """
    注销登录：清空 session，跳回登录页
    """
    request.session.clear()
    return redirect("/login/")


# ========== 个人资料 ==========
def profile(request):
    """
    当前登录管理员的个人资料
    """
    info = request.session.get("info") or {}
    row = models.Admin.objects.filter(id=info.get("id")).first()
    return render(request, "profile.html", {"admin": row})
