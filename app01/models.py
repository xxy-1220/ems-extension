from django.db import models

# 部门模型，类名固定为Department，数据库表 app01_department（已经存在，直接复用）
class Department(models.Model):
    # 部门名称，最长32字符
    title = models.CharField(max_length=32, verbose_name="部门名称")

    class Meta:
        db_table = "app01_department"
        
    # 后台管理页面显示名称
    def __str__(self):
        return self.title


# 用户信息模型
class UserInfo(models.Model):
    name = models.CharField(max_length=16, verbose_name="姓名")
    password = models.CharField(max_length=64, verbose_name="密码")
    age = models.IntegerField(verbose_name="年龄")
    # 账户金额，最大10位数字，保留2位小数
    account = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="账户金额")
    # 创建时间
    create_time = models.DateField(verbose_name="创建时间")
    # 外键关联部门模型Department，字段名叫depart
    depart = models.ForeignKey(to="Department", to_field="id", on_delete=models.CASCADE, verbose_name="所属部门")
    # 性别选项
    gender_choices = ((1, "男"), (2, "女"))
    gender = models.SmallIntegerField(choices=gender_choices, verbose_name="性别")

    def __str__(self):
        return self.name


# 靓号模型
class PrettyNum(models.Model):
    # 号码，最长11位
    mobile = models.CharField(max_length=11, verbose_name="号码")
    # 价格
    price = models.IntegerField(verbose_name="价格", default=0)
    # 级别选项
    level_choices = ((1, "1级"), (2, "2级"), (3, "3级"), (4, "4级"))
    level = models.SmallIntegerField(choices=level_choices, verbose_name="级别", default=1)
    # 状态选项
    status_choices = ((1, "已占用"), (2, "未占用"))
    status = models.SmallIntegerField(choices=status_choices, verbose_name="状态", default=2)

    def __str__(self):
        return self.mobile


# 管理员模型
class Admin(models.Model):
    # 用户名
    username = models.CharField(max_length=32, verbose_name="用户名")
    # 密码（数据库中保存md5加密后的密文）
    password = models.CharField(max_length=64, verbose_name="密码")

    def __str__(self):
        return self.username


# 任务模型（Ajax 提交表单时保存任务）
class Task(models.Model):
    level_choices = ((1, "紧急"), (2, "重要"), (3, "普通"))
    level = models.SmallIntegerField(choices=level_choices, default=3, verbose_name="级别")
    title = models.CharField(max_length=64, verbose_name="标题")
    detail = models.CharField(max_length=255, verbose_name="详细信息", blank=True, default="")
    owner = models.ForeignKey(to="UserInfo", to_field="id", on_delete=models.SET_NULL,
                              null=True, blank=True, verbose_name="负责人")
    create_time = models.DateTimeField(auto_now_add=True, verbose_name="创建时间")

    def __str__(self):
        return self.title


# 订单模型（第18章：Ajax 订单管理）
class Order(models.Model):
    """ 订单 """
    oid = models.CharField(verbose_name="订单号", max_length=64)
    title = models.CharField(verbose_name="名称", max_length=32)
    price = models.IntegerField(verbose_name="价格")

    status_choices = (
        (1, "待支付"),
        (2, "已支付"),
    )
    status = models.SmallIntegerField(verbose_name="状态", choices=status_choices, default=1)
    # admin_id
    admin = models.ForeignKey(verbose_name="管理员", to="Admin", on_delete=models.CASCADE)

    def __str__(self):
        return self.title


# 老板模型（第20章：Form 上传）
class Boss(models.Model):
    """ 老板 """
    name = models.CharField(verbose_name="姓名", max_length=32)
    age = models.IntegerField(verbose_name="年龄")
    img = models.CharField(verbose_name="头像", max_length=128)

    def __str__(self):
        return self.name


# 城市模型（第21章：FileField + MEDIA）
class City(models.Model):
    """ 城市 """
    name = models.CharField(verbose_name="名称", max_length=32)
    count = models.IntegerField(verbose_name="人口")

    # 本质上数据库也是 CharField，自动保存数据
    img = models.FileField(verbose_name="Logo", max_length=128, upload_to="city/")

    def __str__(self):
        return self.name


# 头像预览模型（第20章：ModelForm 上传 + 预览）
class XX(models.Model):
    title = models.CharField(verbose_name="名称", max_length=32)
    image = models.FileField(verbose_name="头像", upload_to="avatar/")

    def __str__(self):
        return self.title
