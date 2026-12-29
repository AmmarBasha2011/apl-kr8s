Last updated: 2026-12-04

# مكتبة kr8s للغة APL

مكتبة kr8s للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kr8s`.

## التثبيت

```
عمار مكتبة تحميل kr8s
```

أو من داخل مشروعك:

```apl
استورد kr8s
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `kr8s`، فلازم تكون متسطبة:

```
pip install kr8s
```

## الكلمات اللي بتضيفها

**82 عنصراً عربياً** (الدوال: 80، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كر_8_س_إنشاء` | `kr8s.create` | دالة |
| `كر_8_س_ابي` | `kr8s.Api` | دالة |
| `كر_8_س_ابي_2` | `kr8s.api` | دالة |
| `كر_8_س_ابي_إنشاء` | `kr8s.Api.create` | دالة |
| `كر_8_س_ابي_ابي_ريساورسيس` | `kr8s.Api.api_resources` | دالة |
| `كر_8_س_ابي_ابي_فيرسيونس` | `kr8s.Api.api_versions` | دالة |
| `كر_8_س_ابي_جلب` | `kr8s.Api.get` | دالة |
| `كر_8_س_ابي_ريوثينتيكات` | `kr8s.Api.reauthenticate` | دالة |
| `كر_8_س_ابي_فيرسيون` | `kr8s.Api.version` | دالة |
| `كر_8_س_ابي_لوكوب_كيند` | `kr8s.Api.lookup_kind` | دالة |
| `كر_8_س_ابي_واتش` | `kr8s.Api.watch` | دالة |
| `كر_8_س_ابي_وهومي` | `kr8s.Api.whoami` | دالة |
| `كر_8_س_بورتفوروارد_بورت_فوروارد` | `kr8s.portforward.PortForward` | دالة |
| `كر_8_س_بورتفوروارد_بورت_فوروارد_إيقاف` | `kr8s.portforward.PortForward.stop` | دالة |
| `كر_8_س_بورتفوروارد_بورت_فوروارد_بدء` | `kr8s.portforward.PortForward.start` | دالة |
| `كر_8_س_بورتفوروارد_بورت_فوروارد_شغّل_فوريفير` | `kr8s.portforward.PortForward.run_forever` | دالة |
| `كر_8_س_جلب` | `kr8s.get` | دالة |
| `كر_8_س_وبجيكتس_API_وبجيكت` | `kr8s.objects.APIObject` | دالة |
| `كر_8_س_وبجيكتس_IP_ادريس` | `kr8s.objects.IPAddress` | دالة |
| `كر_8_س_وبجيكتس_إعداد_طبّق` | `kr8s.objects.ConfigMap` | دالة |
| `كر_8_س_وبجيكتس_بود` | `kr8s.objects.Pod` | دالة |
| `كر_8_س_وبجيكتس_بود_بورتفوروارد` | `kr8s.objects.Pod.portforward` | دالة |
| `كر_8_س_وبجيكتس_بود_توليرات` | `kr8s.objects.Pod.tolerate` | دالة |
| `كر_8_س_وبجيكتس_بود_تيمبلات` | `kr8s.objects.PodTemplate` | دالة |
| `كر_8_س_وبجيكتس_بود_ديسروبتيون_بودجيت` | `kr8s.objects.PodDisruptionBudget` | دالة |
| `كر_8_س_وبجيكتس_بود_ريدي` | `kr8s.objects.Pod.ready` | دالة |
| `كر_8_س_وبجيكتس_بود_لوجس` | `kr8s.objects.Pod.logs` | دالة |
| `كر_8_س_وبجيكتس_بود_يكسيك` | `kr8s.objects.Pod.exec` | دالة |
| `كر_8_س_وبجيكتس_بيرسيستينت_فولوم` | `kr8s.objects.PersistentVolume` | دالة |
| `كر_8_س_وبجيكتس_بيرسيستينت_فولوم_كليم` | `kr8s.objects.PersistentVolumeClaim` | دالة |
| `كر_8_س_وبجيكتس_بيندينج` | `kr8s.objects.Binding` | دالة |
| `كر_8_س_وبجيكتس_تابل` | `kr8s.objects.Table` | دالة |
| `كر_8_س_وبجيكتس_جديد_كلاس` | `kr8s.objects.new_class` | دالة |
| `كر_8_س_وبجيكتس_جلب_كلاس` | `kr8s.objects.get_class` | دالة |
| `كر_8_س_وبجيكتس_جوب` | `kr8s.objects.Job` | دالة |
| `كر_8_س_وبجيكتس_حد_مدى` | `kr8s.objects.LimitRange` | دالة |
| `كر_8_س_وبجيكتس_دايمون_ضبط` | `kr8s.objects.DaemonSet` | دالة |
| `كر_8_س_وبجيكتس_ديبلويمينت` | `kr8s.objects.Deployment` | دالة |
| `كر_8_س_وبجيكتس_ديبلويمينت_بودس` | `kr8s.objects.Deployment.pods` | دالة |
| `كر_8_س_وبجيكتس_ديبلويمينت_ريدي` | `kr8s.objects.Deployment.ready` | دالة |
| `كر_8_س_وبجيكتس_رول` | `kr8s.objects.Role` | دالة |
| `كر_8_س_وبجيكتس_رول_بيندينج` | `kr8s.objects.RoleBinding` | دالة |
| `كر_8_س_وبجيكتس_ريبليكا_ضبط` | `kr8s.objects.ReplicaSet` | دالة |
| `كر_8_س_وبجيكتس_ريبليكاتيون_كونترولير` | `kr8s.objects.ReplicationController` | دالة |
| `كر_8_س_وبجيكتس_ريبليكاتيون_كونترولير_ريدي` | `kr8s.objects.ReplicationController.ready` | دالة |
| `كر_8_س_وبجيكتس_ريساورك_كوتا` | `kr8s.objects.ResourceQuota` | دالة |
| `كر_8_س_وبجيكتس_ستاتيفول_ضبط` | `kr8s.objects.StatefulSet` | دالة |
| `كر_8_س_وبجيكتس_سيرفيك` | `kr8s.objects.Service` | دالة |
| `كر_8_س_وبجيكتس_سيرفيك_CIDR` | `kr8s.objects.ServiceCIDR` | دالة |
| `كر_8_س_وبجيكتس_سيرفيك_اكاونت` | `kr8s.objects.ServiceAccount` | دالة |
| `كر_8_س_وبجيكتس_سيرفيك_بروكسي_هتب_احذف` | `kr8s.objects.Service.proxy_http_delete` | دالة |
| `كر_8_س_وبجيكتس_سيرفيك_بروكسي_هتب_بوت` | `kr8s.objects.Service.proxy_http_put` | دالة |
| `كر_8_س_وبجيكتس_سيرفيك_بروكسي_هتب_بوست` | `kr8s.objects.Service.proxy_http_post` | دالة |
| `كر_8_س_وبجيكتس_سيرفيك_بروكسي_هتب_جلب` | `kr8s.objects.Service.proxy_http_get` | دالة |
| `كر_8_س_وبجيكتس_سيرفيك_بروكسي_هتب_ريكويست` | `kr8s.objects.Service.proxy_http_request` | دالة |
| `كر_8_س_وبجيكتس_سيرفيك_بورتفوروارد` | `kr8s.objects.Service.portforward` | دالة |
| `كر_8_س_وبجيكتس_سيرفيك_ريدي` | `kr8s.objects.Service.ready` | دالة |
| `كر_8_س_وبجيكتس_سيرفيك_ريدي_بودس` | `kr8s.objects.Service.ready_pods` | دالة |
| `كر_8_س_وبجيكتس_سيكريت` | `kr8s.objects.Secret` | دالة |
| `كر_8_س_وبجيكتس_كرون_جوب` | `kr8s.objects.CronJob` | دالة |
| `كر_8_س_وبجيكتس_كلوستير_رول` | `kr8s.objects.ClusterRole` | دالة |
| `كر_8_س_وبجيكتس_كلوستير_رول_بيندينج` | `kr8s.objects.ClusterRoleBinding` | دالة |
| `كر_8_س_وبجيكتس_كوستوم_ريساورك_ديفينيتيون` | `kr8s.objects.CustomResourceDefinition` | دالة |
| `كر_8_س_وبجيكتس_كومبونينت_ستاتوس` | `kr8s.objects.ComponentStatus` | دالة |
| `كر_8_س_وبجيكتس_كونترولير_ريفيسيون` | `kr8s.objects.ControllerRevision` | دالة |
| `كر_8_س_وبجيكتس_ناميسباك` | `kr8s.objects.Namespace` | دالة |
| `كر_8_س_وبجيكتس_نود` | `kr8s.objects.Node` | دالة |
| `كر_8_س_وبجيكتس_نود_تينت` | `kr8s.objects.Node.taint` | دالة |
| `كر_8_س_وبجيكتس_نود_كوردون` | `kr8s.objects.Node.cordon` | دالة |
| `كر_8_س_وبجيكتس_نود_ونكوردون` | `kr8s.objects.Node.uncordon` | دالة |
| `كر_8_س_وبجيكتس_نيتورك_بوليسي` | `kr8s.objects.NetworkPolicy` | دالة |
| `كر_8_س_وبجيكتس_هوريزونتال_بود_اوتوسكالير` | `kr8s.objects.HorizontalPodAutoscaler` | دالة |
| `كر_8_س_وبجيكتس_وبجيكت_فروم_اسم_نوع` | `kr8s.objects.object_from_name_type` | دالة |
| `كر_8_س_وبجيكتس_وبجيكت_فروم_سبيك` | `kr8s.objects.object_from_spec` | دالة |
| `كر_8_س_وبجيكتس_وبجيكتس_فروم_فيليس` | `kr8s.objects.objects_from_files` | دالة |
| `كر_8_س_وبجيكتس_يفينت` | `kr8s.objects.Event` | دالة |
| `كر_8_س_وبجيكتس_ينجريس` | `kr8s.objects.Ingress` | دالة |
| `كر_8_س_وبجيكتس_ينجريس_كلاس` | `kr8s.objects.IngressClass` | دالة |
| `كر_8_س_وبجيكتس_يندبوينتس` | `kr8s.objects.Endpoints` | دالة |
| `كر_8_س_وهومي` | `kr8s.whoami` | دالة |
| `كر_8_س_ALL` | `kr8s.ALL` | ثابت |
| `كر_8_س_وبجيكتس_TYPE_تشيكينج` | `kr8s.objects.TYPE_CHECKING` | ثابت |
