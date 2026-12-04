"""مولّد تلقائياً — مكتبة kr8s لـ APL.

مكتبة kr8s للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kr8s، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KR8S_FUNCS = {
    "كر_8_س_إنشاء": "kr8s.create",
    "كر_8_س_ابي": "kr8s.Api",
    "كر_8_س_ابي_2": "kr8s.api",
    "كر_8_س_ابي_إنشاء": "kr8s.Api.create",
    "كر_8_س_ابي_ابي_ريساورسيس": "kr8s.Api.api_resources",
    "كر_8_س_ابي_ابي_فيرسيونس": "kr8s.Api.api_versions",
    "كر_8_س_ابي_جلب": "kr8s.Api.get",
    "كر_8_س_ابي_ريوثينتيكات": "kr8s.Api.reauthenticate",
    "كر_8_س_ابي_فيرسيون": "kr8s.Api.version",
    "كر_8_س_ابي_لوكوب_كيند": "kr8s.Api.lookup_kind",
    "كر_8_س_ابي_واتش": "kr8s.Api.watch",
    "كر_8_س_ابي_وهومي": "kr8s.Api.whoami",
    "كر_8_س_بورتفوروارد_بورت_فوروارد": "kr8s.portforward.PortForward",
    "كر_8_س_بورتفوروارد_بورت_فوروارد_إيقاف": "kr8s.portforward.PortForward.stop",
    "كر_8_س_بورتفوروارد_بورت_فوروارد_بدء": "kr8s.portforward.PortForward.start",
    "كر_8_س_بورتفوروارد_بورت_فوروارد_شغّل_فوريفير": "kr8s.portforward.PortForward.run_forever",
    "كر_8_س_جلب": "kr8s.get",
    "كر_8_س_وبجيكتس_API_وبجيكت": "kr8s.objects.APIObject",
    "كر_8_س_وبجيكتس_IP_ادريس": "kr8s.objects.IPAddress",
    "كر_8_س_وبجيكتس_إعداد_طبّق": "kr8s.objects.ConfigMap",
    "كر_8_س_وبجيكتس_بود": "kr8s.objects.Pod",
    "كر_8_س_وبجيكتس_بود_بورتفوروارد": "kr8s.objects.Pod.portforward",
    "كر_8_س_وبجيكتس_بود_توليرات": "kr8s.objects.Pod.tolerate",
    "كر_8_س_وبجيكتس_بود_تيمبلات": "kr8s.objects.PodTemplate",
    "كر_8_س_وبجيكتس_بود_ديسروبتيون_بودجيت": "kr8s.objects.PodDisruptionBudget",
    "كر_8_س_وبجيكتس_بود_ريدي": "kr8s.objects.Pod.ready",
    "كر_8_س_وبجيكتس_بود_لوجس": "kr8s.objects.Pod.logs",
    "كر_8_س_وبجيكتس_بود_يكسيك": "kr8s.objects.Pod.exec",
    "كر_8_س_وبجيكتس_بيرسيستينت_فولوم": "kr8s.objects.PersistentVolume",
    "كر_8_س_وبجيكتس_بيرسيستينت_فولوم_كليم": "kr8s.objects.PersistentVolumeClaim",
    "كر_8_س_وبجيكتس_بيندينج": "kr8s.objects.Binding",
    "كر_8_س_وبجيكتس_تابل": "kr8s.objects.Table",
    "كر_8_س_وبجيكتس_جديد_كلاس": "kr8s.objects.new_class",
    "كر_8_س_وبجيكتس_جلب_كلاس": "kr8s.objects.get_class",
    "كر_8_س_وبجيكتس_جوب": "kr8s.objects.Job",
    "كر_8_س_وبجيكتس_حد_مدى": "kr8s.objects.LimitRange",
    "كر_8_س_وبجيكتس_دايمون_ضبط": "kr8s.objects.DaemonSet",
    "كر_8_س_وبجيكتس_ديبلويمينت": "kr8s.objects.Deployment",
    "كر_8_س_وبجيكتس_ديبلويمينت_بودس": "kr8s.objects.Deployment.pods",
    "كر_8_س_وبجيكتس_ديبلويمينت_ريدي": "kr8s.objects.Deployment.ready",
    "كر_8_س_وبجيكتس_رول": "kr8s.objects.Role",
    "كر_8_س_وبجيكتس_رول_بيندينج": "kr8s.objects.RoleBinding",
    "كر_8_س_وبجيكتس_ريبليكا_ضبط": "kr8s.objects.ReplicaSet",
    "كر_8_س_وبجيكتس_ريبليكاتيون_كونترولير": "kr8s.objects.ReplicationController",
    "كر_8_س_وبجيكتس_ريبليكاتيون_كونترولير_ريدي": "kr8s.objects.ReplicationController.ready",
    "كر_8_س_وبجيكتس_ريساورك_كوتا": "kr8s.objects.ResourceQuota",
    "كر_8_س_وبجيكتس_ستاتيفول_ضبط": "kr8s.objects.StatefulSet",
    "كر_8_س_وبجيكتس_سيرفيك": "kr8s.objects.Service",
    "كر_8_س_وبجيكتس_سيرفيك_CIDR": "kr8s.objects.ServiceCIDR",
    "كر_8_س_وبجيكتس_سيرفيك_اكاونت": "kr8s.objects.ServiceAccount",
    "كر_8_س_وبجيكتس_سيرفيك_بروكسي_هتب_احذف": "kr8s.objects.Service.proxy_http_delete",
    "كر_8_س_وبجيكتس_سيرفيك_بروكسي_هتب_بوت": "kr8s.objects.Service.proxy_http_put",
    "كر_8_س_وبجيكتس_سيرفيك_بروكسي_هتب_بوست": "kr8s.objects.Service.proxy_http_post",
    "كر_8_س_وبجيكتس_سيرفيك_بروكسي_هتب_جلب": "kr8s.objects.Service.proxy_http_get",
    "كر_8_س_وبجيكتس_سيرفيك_بروكسي_هتب_ريكويست": "kr8s.objects.Service.proxy_http_request",
    "كر_8_س_وبجيكتس_سيرفيك_بورتفوروارد": "kr8s.objects.Service.portforward",
    "كر_8_س_وبجيكتس_سيرفيك_ريدي": "kr8s.objects.Service.ready",
    "كر_8_س_وبجيكتس_سيرفيك_ريدي_بودس": "kr8s.objects.Service.ready_pods",
    "كر_8_س_وبجيكتس_سيكريت": "kr8s.objects.Secret",
    "كر_8_س_وبجيكتس_كرون_جوب": "kr8s.objects.CronJob",
    "كر_8_س_وبجيكتس_كلوستير_رول": "kr8s.objects.ClusterRole",
    "كر_8_س_وبجيكتس_كلوستير_رول_بيندينج": "kr8s.objects.ClusterRoleBinding",
    "كر_8_س_وبجيكتس_كوستوم_ريساورك_ديفينيتيون": "kr8s.objects.CustomResourceDefinition",
    "كر_8_س_وبجيكتس_كومبونينت_ستاتوس": "kr8s.objects.ComponentStatus",
    "كر_8_س_وبجيكتس_كونترولير_ريفيسيون": "kr8s.objects.ControllerRevision",
    "كر_8_س_وبجيكتس_ناميسباك": "kr8s.objects.Namespace",
    "كر_8_س_وبجيكتس_نود": "kr8s.objects.Node",
    "كر_8_س_وبجيكتس_نود_تينت": "kr8s.objects.Node.taint",
    "كر_8_س_وبجيكتس_نود_كوردون": "kr8s.objects.Node.cordon",
    "كر_8_س_وبجيكتس_نود_ونكوردون": "kr8s.objects.Node.uncordon",
    "كر_8_س_وبجيكتس_نيتورك_بوليسي": "kr8s.objects.NetworkPolicy",
    "كر_8_س_وبجيكتس_هوريزونتال_بود_اوتوسكالير": "kr8s.objects.HorizontalPodAutoscaler",
    "كر_8_س_وبجيكتس_وبجيكت_فروم_اسم_نوع": "kr8s.objects.object_from_name_type",
    "كر_8_س_وبجيكتس_وبجيكت_فروم_سبيك": "kr8s.objects.object_from_spec",
    "كر_8_س_وبجيكتس_وبجيكتس_فروم_فيليس": "kr8s.objects.objects_from_files",
    "كر_8_س_وبجيكتس_يفينت": "kr8s.objects.Event",
    "كر_8_س_وبجيكتس_ينجريس": "kr8s.objects.Ingress",
    "كر_8_س_وبجيكتس_ينجريس_كلاس": "kr8s.objects.IngressClass",
    "كر_8_س_وبجيكتس_يندبوينتس": "kr8s.objects.Endpoints",
    "كر_8_س_وهومي": "kr8s.whoami",
}

KR8S_CONSTS = {
    "كر_8_س_ALL": "kr8s.ALL",
    "كر_8_س_وبجيكتس_TYPE_تشيكينج": "kr8s.objects.TYPE_CHECKING",
}

IMPORT_MODULES = ['kr8s', 'kr8s.objects', 'kr8s.portforward']
IMPORT_CHECK = r"(?<![\w.])(?:kr8s)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KR8S_HELP = [
    "# kr8s - مكتبة kr8s للغة APL",
]

_KR8S_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kr8s_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KR8S_CONSTS:
        return KR8S_CONSTS[word]
    if word in KR8S_FUNCS:
        return KR8S_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KR8S_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KR8S_TOKEN.sub(_kr8s_replace, text)
