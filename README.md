# مكتبة rolo للغة APL

مكتبة rolo للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rolo`.

## التثبيت

```
عمار مكتبة تحميل rolo
```

أو من داخل مشروعك:

```apl
استورد rolo
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rolo`، فلازم تكون متسطبة:

```
pip install rolo
```

## الكلمات اللي بتضيفها

**197 عنصراً عربياً** (الدوال: 192، الثوابت: 5).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رولو_اسجي_ASGI_ادابتير` | `rolo.asgi.ASGIAdapter` | دالة |
| `رولو_اسجي_ASGI_ادابتير_إلى_وسجي_ينفيرونمينت` | `rolo.asgi.ASGIAdapter.to_wsgi_environment` | دالة |
| `رولو_اسجي_ASGI_ادابتير_إلى_ويبسوكيت_ينفيرونمينت` | `rolo.asgi.ASGIAdapter.to_websocket_environment` | دالة |
| `رولو_اسجي_ASGI_ادابتير_هاندل_ليفيسبان` | `rolo.asgi.ASGIAdapter.handle_lifespan` | دالة |
| `رولو_اسجي_ASGI_ادابتير_هاندل_هتب` | `rolo.asgi.ASGIAdapter.handle_http` | دالة |
| `رولو_اسجي_ASGI_ادابتير_هاندل_ويبسوكيت` | `rolo.asgi.ASGIAdapter.handle_websocket` | دالة |
| `رولو_اسجي_ASGI_ليفيسبان_ليستينير` | `rolo.asgi.ASGILifespanListener` | دالة |
| `رولو_اسجي_ASGI_ليفيسبان_ليستينير_عند_ستارتوب` | `rolo.asgi.ASGILifespanListener.on_startup` | دالة |
| `رولو_اسجي_ASGI_ليفيسبان_ليستينير_عند_شوتدون` | `rolo.asgi.ASGILifespanListener.on_shutdown` | دالة |
| `رولو_اسجي_ASGI_ويب_سوكيت_ادابتير` | `rolo.asgi.ASGIWebSocketAdapter` | دالة |
| `رولو_اسجي_ASGI_ويب_سوكيت_ادابتير_أغلق` | `rolo.asgi.ASGIWebSocketAdapter.close` | دالة |
| `رولو_اسجي_ASGI_ويب_سوكيت_ادابتير_اسجي_ريسيف` | `rolo.asgi.ASGIWebSocketAdapter.asgi_receive` | دالة |
| `رولو_اسجي_ASGI_ويب_سوكيت_ادابتير_اسجي_ريسيف_اسينك` | `rolo.asgi.ASGIWebSocketAdapter.asgi_receive_async` | دالة |
| `رولو_اسجي_ASGI_ويب_سوكيت_ادابتير_اسجي_سيند` | `rolo.asgi.ASGIWebSocketAdapter.asgi_send` | دالة |
| `رولو_اسجي_ASGI_ويب_سوكيت_ادابتير_اسجي_سيند_اسينك` | `rolo.asgi.ASGIWebSocketAdapter.asgi_send_async` | دالة |
| `رولو_اسجي_ASGI_ويب_سوكيت_ادابتير_اكسيبت` | `rolo.asgi.ASGIWebSocketAdapter.accept` | دالة |
| `رولو_اسجي_ASGI_ويب_سوكيت_ادابتير_انتظار_كلوسيد` | `rolo.asgi.ASGIWebSocketAdapter.wait_closed` | دالة |
| `رولو_اسجي_ASGI_ويب_سوكيت_ادابتير_ريجيكت` | `rolo.asgi.ASGIWebSocketAdapter.reject` | دالة |
| `رولو_اسجي_ASGI_ويب_سوكيت_ادابتير_ريسيف` | `rolo.asgi.ASGIWebSocketAdapter.receive` | دالة |
| `رولو_اسجي_ASGI_ويب_سوكيت_ادابتير_سيند` | `rolo.asgi.ASGIWebSocketAdapter.send` | دالة |
| `رولو_اسجي_إنشاء_وسجي_ينبوت` | `rolo.asgi.create_wsgi_input` | دالة |
| `رولو_اسجي_بوبولات_وسجي_ينفيرونمينت` | `rolo.asgi.populate_wsgi_environment` | دالة |
| `رولو_اسجي_راو_HTTP_ريكويست_يفينت_تدفق_ادابتير` | `rolo.asgi.RawHTTPRequestEventStreamAdapter` | دالة |
| `رولو_اسجي_راو_HTTP_ريكويست_يفينت_تدفق_ادابتير_ريدابل` | `rolo.asgi.RawHTTPRequestEventStreamAdapter.readable` | دالة |
| `رولو_اسجي_راو_HTTP_ريكويست_يفينت_تدفق_ادابتير_ريدينتو` | `rolo.asgi.RawHTTPRequestEventStreamAdapter.readinto` | دالة |
| `رولو_اسجي_وسجي_بدء_ريسبونس` | `rolo.asgi.WsgiStartResponse` | دالة |
| `رولو_اسجي_وسجي_بدء_ريسبونس_أغلق` | `rolo.asgi.WsgiStartResponse.close` | دالة |
| `رولو_اسجي_وسجي_بدء_ريسبونس_اكتب` | `rolo.asgi.WsgiStartResponse.write` | دالة |
| `رولو_اسجي_وسجي_بدء_ريسبونس_اكتب_تزامن` | `rolo.asgi.WsgiStartResponse.write_sync` | دالة |
| `رولو_اسجي_وسجي_بدء_ريسبونس_بدء_ريسبونس_تزامن` | `rolo.asgi.WsgiStartResponse.start_response_sync` | دالة |
| `رولو_بروكسي_بروكسي` | `rolo.proxy.Proxy` | دالة |
| `رولو_بروكسي_بروكسي_أغلق` | `rolo.proxy.Proxy.close` | دالة |
| `رولو_بروكسي_بروكسي_ريكويست` | `rolo.proxy.Proxy.request` | دالة |
| `رولو_بروكسي_بروكسي_فوروارد` | `rolo.proxy.Proxy.forward` | دالة |
| `رولو_بروكسي_بروكسي_هاندلير` | `rolo.proxy.ProxyHandler` | دالة |
| `رولو_بروكسي_بروكسي_هاندلير_أغلق` | `rolo.proxy.ProxyHandler.close` | دالة |
| `رولو_بروكسي_فوروارد` | `rolo.proxy.forward` | دالة |
| `رولو_جاتيوي_اسجي_اسجي_جاتيوي` | `rolo.gateway.asgi.AsgiGateway` | دالة |
| `رولو_جاتيوي_اسجي_اسجي_جاتيوي_أغلق` | `rolo.gateway.asgi.AsgiGateway.close` | دالة |
| `رولو_جاتيوي_جاتيوي_جاتيوي` | `rolo.gateway.gateway.Gateway` | دالة |
| `رولو_جاتيوي_جاتيوي_جاتيوي_اكسيبت` | `rolo.gateway.gateway.Gateway.accept` | دالة |
| `رولو_جاتيوي_جاتيوي_جاتيوي_بروسيس` | `rolo.gateway.gateway.Gateway.process` | دالة |
| `رولو_جاتيوي_جاتيوي_جاتيوي_جديد_سلسلة` | `rolo.gateway.gateway.Gateway.new_chain` | دالة |
| `رولو_جاتيوي_سلسلة_استثناء_هاندلير` | `rolo.gateway.chain.ExceptionHandler` | دالة |
| `رولو_جاتيوي_سلسلة_استدعاء_ساف` | `rolo.gateway.chain.call_safe` | دالة |
| `رولو_جاتيوي_سلسلة_ريكويست_كونتيكست` | `rolo.gateway.chain.RequestContext` | دالة |
| `رولو_جاتيوي_سلسلة_ريكويست_كونتيكست_جلب` | `rolo.gateway.chain.RequestContext.get` | دالة |
| `رولو_جاتيوي_سلسلة_كومبوسيت_استثناء_هاندلير` | `rolo.gateway.chain.CompositeExceptionHandler` | دالة |
| `رولو_جاتيوي_سلسلة_كومبوسيت_استثناء_هاندلير_ألحق` | `rolo.gateway.chain.CompositeExceptionHandler.append` | دالة |
| `رولو_جاتيوي_سلسلة_كومبوسيت_استثناء_هاندلير_احذف` | `rolo.gateway.chain.CompositeExceptionHandler.remove` | دالة |
| `رولو_جاتيوي_سلسلة_كومبوسيت_ريسبونس_هاندلير` | `rolo.gateway.chain.CompositeResponseHandler` | دالة |
| `رولو_جاتيوي_سلسلة_كومبوسيت_فيناليزير` | `rolo.gateway.chain.CompositeFinalizer` | دالة |
| `رولو_جاتيوي_سلسلة_كومبوسيت_هاندلير` | `rolo.gateway.chain.CompositeHandler` | دالة |
| `رولو_جاتيوي_سلسلة_كومبوسيت_هاندلير_ألحق` | `rolo.gateway.chain.CompositeHandler.append` | دالة |
| `رولو_جاتيوي_سلسلة_كومبوسيت_هاندلير_احذف` | `rolo.gateway.chain.CompositeHandler.remove` | دالة |
| `رولو_جاتيوي_سلسلة_هاندلير` | `rolo.gateway.chain.Handler` | دالة |
| `رولو_جاتيوي_سلسلة_هاندلير_سلسلة` | `rolo.gateway.chain.HandlerChain` | دالة |
| `رولو_جاتيوي_سلسلة_هاندلير_سلسلة_إيقاف` | `rolo.gateway.chain.HandlerChain.stop` | دالة |
| `رولو_جاتيوي_سلسلة_هاندلير_سلسلة_تيرمينات` | `rolo.gateway.chain.HandlerChain.terminate` | دالة |
| `رولو_جاتيوي_سلسلة_هاندلير_سلسلة_ثرو` | `rolo.gateway.chain.HandlerChain.throw` | دالة |
| `رولو_جاتيوي_سلسلة_هاندلير_سلسلة_ريسبوند` | `rolo.gateway.chain.HandlerChain.respond` | دالة |
| `رولو_جاتيوي_سلسلة_هاندلير_سلسلة_هاندل` | `rolo.gateway.chain.HandlerChain.handle` | دالة |
| `رولو_جاتيوي_هاندليرس_راوتير_هاندلير` | `rolo.gateway.handlers.RouterHandler` | دالة |
| `رولو_جاتيوي_هاندليرس_ويركزيوج_استثناء_هاندلير` | `rolo.gateway.handlers.WerkzeugExceptionHandler` | دالة |
| `رولو_جاتيوي_هاندليرس_يمبتي_ريسبونس_هاندلير` | `rolo.gateway.handlers.EmptyResponseHandler` | دالة |
| `رولو_جاتيوي_هاندليرس_يمبتي_ريسبونس_هاندلير_بوبولات_افتراضي_ريسبونس` | `rolo.gateway.handlers.EmptyResponseHandler.populate_default_response` | دالة |
| `رولو_جاتيوي_هاندليرس_يمبتي_ريسبونس_هاندلير_هل_يمبتي_ريسبونس` | `rolo.gateway.handlers.EmptyResponseHandler.is_empty_response` | دالة |
| `رولو_جاتيوي_وسجي_وسجي_جاتيوي` | `rolo.gateway.wsgi.WsgiGateway` | دالة |
| `رولو_راوتينج_بيدانتيك_بيدانتيك_هاندلير_ديسباتشير` | `rolo.routing.pydantic.PydanticHandlerDispatcher` | دالة |
| `رولو_راوتينج_بيدانتيك_بيدانتيك_هاندلير_ديسباتشير_بوبولات_ريسبونس` | `rolo.routing.pydantic.PydanticHandlerDispatcher.populate_response` | دالة |
| `رولو_راوتينج_بيدانتيك_بيدانتيك_هاندلير_ديسباتشير_ينفوك_يندبوينت` | `rolo.routing.pydantic.PydanticHandlerDispatcher.invoke_endpoint` | دالة |
| `رولو_راوتينج_راوتير_استدعاء_يندبوينت` | `rolo.routing.router.call_endpoint` | دالة |
| `رولو_راوتينج_راوتير_ديسباتشير` | `rolo.routing.router.Dispatcher` | دالة |
| `رولو_راوتينج_راوتير_راوت` | `rolo.routing.router.route` | دالة |
| `رولو_راوتينج_راوتير_راوتير` | `rolo.routing.router.Router` | دالة |
| `رولو_راوتينج_راوتير_راوتير_أضف` | `rolo.routing.router.Router.add` | دالة |
| `رولو_راوتينج_راوتير_راوتير_أضف_رول` | `rolo.routing.router.Router.add_rule` | دالة |
| `رولو_راوتينج_راوتير_راوتير_احذف` | `rolo.routing.router.Router.remove` | دالة |
| `رولو_راوتينج_راوتير_راوتير_ديسباتش` | `rolo.routing.router.Router.dispatch` | دالة |
| `رولو_راوتينج_راوتير_راوتير_راوت` | `rolo.routing.router.Router.route` | دالة |
| `رولو_راوتينج_راوتير_راوتير_وسجي` | `rolo.routing.router.Router.wsgi` | دالة |
| `رولو_راوتينج_روليس_رول_ادابتير` | `rolo.routing.rules.RuleAdapter` | دالة |
| `رولو_راوتينج_روليس_رول_ادابتير_جلب_روليس` | `rolo.routing.rules.RuleAdapter.get_rules` | دالة |
| `رولو_راوتينج_روليس_رول_جمّع` | `rolo.routing.rules.RuleGroup` | دالة |
| `رولو_راوتينج_روليس_رول_جمّع_جلب_روليس` | `rolo.routing.rules.RuleGroup.get_rules` | دالة |
| `رولو_راوتينج_روليس_ويث_هوست` | `rolo.routing.rules.WithHost` | دالة |
| `رولو_راوتينج_روليس_ويث_هوست_جلب_روليس` | `rolo.routing.rules.WithHost.get_rules` | دالة |
| `رولو_راوتينج_ريساورك_ريساورك` | `rolo.routing.resource.Resource` | دالة |
| `رولو_راوتينج_ريساورك_ريساورك_2` | `rolo.routing.resource.resource` | دالة |
| `رولو_راوتينج_ريساورك_ريساورك_جلب_روليس` | `rolo.routing.resource.Resource.get_rules` | دالة |
| `رولو_راوتينج_كونفيرتير_بورت_كونفيرتير` | `rolo.routing.converter.PortConverter` | دالة |
| `رولو_راوتينج_كونفيرتير_بورت_كونفيرتير_إلى_بيثون` | `rolo.routing.converter.PortConverter.to_python` | دالة |
| `رولو_راوتينج_كونفيرتير_ريجيكس_كونفيرتير` | `rolo.routing.converter.RegexConverter` | دالة |
| `رولو_راوتينج_هاندلير_هاندلير` | `rolo.routing.handler.Handler` | دالة |
| `رولو_راوتينج_هاندلير_هاندلير_ديسباتشير` | `rolo.routing.handler.HandlerDispatcher` | دالة |
| `رولو_راوتينج_هاندلير_هاندلير_ديسباتشير_2` | `rolo.routing.handler.handler_dispatcher` | دالة |
| `رولو_راوتينج_هاندلير_هاندلير_ديسباتشير_إلى_ريسبونس` | `rolo.routing.handler.HandlerDispatcher.to_response` | دالة |
| `رولو_راوتينج_هاندلير_هاندلير_ديسباتشير_بوبولات_ريسبونس` | `rolo.routing.handler.HandlerDispatcher.populate_response` | دالة |
| `رولو_راوتينج_هاندلير_هاندلير_ديسباتشير_ينفوك_يندبوينت` | `rolo.routing.handler.HandlerDispatcher.invoke_endpoint` | دالة |
| `رولو_ريسبونس_ريسبونس` | `rolo.response.Response` | دالة |
| `رولو_ريسبونس_ريسبونس_إلى_ريدونلي_ريسبونس_قاموس` | `rolo.response.Response.to_readonly_response_dict` | دالة |
| `رولو_ريسبونس_ريسبونس_حدّث_فروم` | `rolo.response.Response.update_from` | دالة |
| `رولو_ريسبونس_ريسبونس_ضبط_جسون` | `rolo.response.Response.set_json` | دالة |
| `رولو_ريسبونس_ريسبونس_ضبط_ريسبونس` | `rolo.response.Response.set_response` | دالة |
| `رولو_ريسبونس_ريسبونس_فور_جسون` | `rolo.response.Response.for_json` | دالة |
| `رولو_ريسبونس_ريسبونس_فور_ريساورك` | `rolo.response.Response.for_resource` | دالة |
| `رولو_ريكويست_جلب_راو_أساس_ورل` | `rolo.request.get_raw_base_url` | دالة |
| `رولو_ريكويست_جلب_راو_كورينت_ورل` | `rolo.request.get_raw_current_url` | دالة |
| `رولو_ريكويست_جلب_راو_مسار` | `rolo.request.get_raw_path` | دالة |
| `رولو_ريكويست_جلب_فول_راو_مسار` | `rolo.request.get_full_raw_path` | دالة |
| `رولو_ريكويست_دومي_وسجي_ينفيرونمينت` | `rolo.request.dummy_wsgi_environment` | دالة |
| `رولو_ريكويست_ريستور_بيلود` | `rolo.request.restore_payload` | دالة |
| `رولو_ريكويست_ريكويست` | `rolo.request.Request` | دالة |
| `رولو_ريكويست_ريكويست_ابليكاتيون` | `rolo.request.Request.application` | دالة |
| `رولو_ريكويست_ضبط_ينفيرونمينت_هيديرس` | `rolo.request.set_environment_headers` | دالة |
| `رولو_سيرفينج_تويستيد_إلى_فلات_هيدير_قائمة` | `rolo.serving.twisted.to_flat_header_list` | دالة |
| `رولو_سيرفينج_تويستيد_إلى_ويبسوكيت_ينفيرونمينت` | `rolo.serving.twisted.to_websocket_environment` | دالة |
| `رولو_سيرفينج_تويستيد_بريور_كنوليدج_HTTP_تشانيل_بروتوكول` | `rolo.serving.twisted.PriorKnowledgeHTTPChannelProtocol` | دالة |
| `رولو_سيرفينج_تويستيد_بريور_كنوليدج_HTTP_تشانيل_بروتوكول_بيانات_ريسيفيد` | `rolo.serving.twisted.PriorKnowledgeHTTPChannelProtocol.dataReceived` | دالة |
| `رولو_سيرفينج_تويستيد_تويستيد_جاتيوي` | `rolo.serving.twisted.TwistedGateway` | دالة |
| `رولو_سيرفينج_تويستيد_تويستيد_ريكويست_ادابتير` | `rolo.serving.twisted.TwistedRequestAdapter` | دالة |
| `رولو_سيرفينج_تويستيد_تويستيد_ريكويست_هيدير_ادابتير` | `rolo.serving.twisted.TwistedRequestHeaderAdapter` | دالة |
| `رولو_سيرفينج_تويستيد_تويستيد_ريكويست_هيدير_ادابتير_احذف_هيدير` | `rolo.serving.twisted.TwistedRequestHeaderAdapter.removeHeader` | دالة |
| `رولو_سيرفينج_تويستيد_تويستيد_ريكويست_هيدير_ادابتير_ريميمبير_هيدير_كاسينج` | `rolo.serving.twisted.TwistedRequestHeaderAdapter.rememberHeaderCasing` | دالة |
| `رولو_سيرفينج_تويستيد_تويستيد_ريكويست_هيدير_ادابتير_ضبط_راو_هيديرس` | `rolo.serving.twisted.TwistedRequestHeaderAdapter.setRawHeaders` | دالة |
| `رولو_سيرفينج_تويستيد_تويستيد_هيدير_ادابتير` | `rolo.serving.twisted.TwistedHeaderAdapter` | دالة |
| `رولو_سيرفينج_تويستيد_تويستيد_هيدير_ادابتير_جلب_كل_راو_هيديرس` | `rolo.serving.twisted.TwistedHeaderAdapter.getAllRawHeaders` | دالة |
| `رولو_سيرفينج_تويستيد_تويستيد_هيدير_ادابتير_ريميمبير_هيدير_كاسينج` | `rolo.serving.twisted.TwistedHeaderAdapter.rememberHeaderCasing` | دالة |
| `رولو_سيرفينج_تويستيد_تويستيد_ويب_سوكيت_ادابتير` | `rolo.serving.twisted.TwistedWebSocketAdapter` | دالة |
| `رولو_سيرفينج_تويستيد_تويستيد_ويب_سوكيت_ادابتير_أغلق` | `rolo.serving.twisted.TwistedWebSocketAdapter.close` | دالة |
| `رولو_سيرفينج_تويستيد_تويستيد_ويب_سوكيت_ادابتير_اكسيبت` | `rolo.serving.twisted.TwistedWebSocketAdapter.accept` | دالة |
| `رولو_سيرفينج_تويستيد_تويستيد_ويب_سوكيت_ادابتير_ريجيكت` | `rolo.serving.twisted.TwistedWebSocketAdapter.reject` | دالة |
| `رولو_سيرفينج_تويستيد_تويستيد_ويب_سوكيت_ادابتير_ريسيف` | `rolo.serving.twisted.TwistedWebSocketAdapter.receive` | دالة |
| `رولو_سيرفينج_تويستيد_تويستيد_ويب_سوكيت_ادابتير_سيند` | `rolo.serving.twisted.TwistedWebSocketAdapter.send` | دالة |
| `رولو_سيرفينج_تويستيد_جاتيوي_ريساورك` | `rolo.serving.twisted.GatewayResource` | دالة |
| `رولو_سيرفينج_تويستيد_حدّث_وسجي_ينفيرونمينت` | `rolo.serving.twisted.update_wsgi_environment` | دالة |
| `رولو_سيرفينج_تويستيد_هيدير_بريسيرفينج_HTTP_تشانيل` | `rolo.serving.twisted.HeaderPreservingHTTPChannel` | دالة |
| `رولو_سيرفينج_تويستيد_هيدير_بريسيرفينج_HTTP_تشانيل_اكتب_هيديرس` | `rolo.serving.twisted.HeaderPreservingHTTPChannel.writeHeaders` | دالة |
| `رولو_سيرفينج_تويستيد_هيدير_بريسيرفينج_HTTP_تشانيل_بروتوكول_فاكتوري` | `rolo.serving.twisted.HeaderPreservingHTTPChannel.protocol_factory` | دالة |
| `رولو_سيرفينج_تويستيد_هيدير_بريسيرفينج_HTTP_تشانيل_هل_سيكور` | `rolo.serving.twisted.HeaderPreservingHTTPChannel.isSecure` | دالة |
| `رولو_سيرفينج_تويستيد_هيدير_بريسيرفينج_HTTP_تشانيل_هيدير_ريسيفيد` | `rolo.serving.twisted.HeaderPreservingHTTPChannel.headerReceived` | دالة |
| `رولو_سيرفينج_تويستيد_هيدير_بريسيرفينج_WSGI_ريساورك` | `rolo.serving.twisted.HeaderPreservingWSGIResource` | دالة |
| `رولو_سيرفينج_تويستيد_هيدير_بريسيرفينج_WSGI_ريساورك_ريندير` | `rolo.serving.twisted.HeaderPreservingWSGIResource.render` | دالة |
| `رولو_سيرفينج_تويستيد_هيدير_بريسيرفينج_WSGI_ريسبونس` | `rolo.serving.twisted.HeaderPreservingWSGIResponse` | دالة |
| `رولو_سيرفينج_تويستيد_هيدير_بريسيرفينج_WSGI_ريسبونس_بدء_ريسبونس` | `rolo.serving.twisted.HeaderPreservingWSGIResponse.startResponse` | دالة |
| `رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل` | `rolo.serving.twisted.WebSocketChannel` | دالة |
| `رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل_أغلق` | `rolo.serving.twisted.WebSocketChannel.close` | دالة |
| `رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل_إيقاف_برودوسينج` | `rolo.serving.twisted.WebSocketChannel.stopProducing` | دالة |
| `رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل_باوس_برودوسينج` | `rolo.serving.twisted.WebSocketChannel.pauseProducing` | دالة |
| `رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل_بيانات_ريسيفيد` | `rolo.serving.twisted.WebSocketChannel.dataReceived` | دالة |
| `رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل_ريسوم_برودوسينج` | `rolo.serving.twisted.WebSocketChannel.resumeProducing` | دالة |
| `رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل_كونيكتيون_لوست` | `rolo.serving.twisted.WebSocketChannel.connectionLost` | دالة |
| `رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل_وس_أغلق` | `rolo.serving.twisted.WebSocketChannel.wsClose` | دالة |
| `رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل_وس_ريجيكت` | `rolo.serving.twisted.WebSocketChannel.wsReject` | دالة |
| `رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل_وس_سيند` | `rolo.serving.twisted.WebSocketChannel.wsSend` | دالة |
| `رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل_ينيتيات_وبجراد` | `rolo.serving.twisted.WebSocketChannel.initiateUpgrade` | دالة |
| `رولو_سيرفينج_تويستيد_ويبسوكيت_ريساورك_مزخرف` | `rolo.serving.twisted.WebsocketResourceDecorator` | دالة |
| `رولو_سيرفينج_تويستيد_ويبسوكيت_ريساورك_مزخرف_ريندير` | `rolo.serving.twisted.WebsocketResourceDecorator.render` | دالة |
| `رولو_كلينت_سيمبل_ريكويستس_كلينت` | `rolo.client.SimpleRequestsClient` | دالة |
| `رولو_كلينت_سيمبل_ريكويستس_كلينت_أغلق` | `rolo.client.SimpleRequestsClient.close` | دالة |
| `رولو_كلينت_سيمبل_ريكويستس_كلينت_ريكويست` | `rolo.client.SimpleRequestsClient.request` | دالة |
| `رولو_كلينت_ماك_ريكويست` | `rolo.client.make_request` | دالة |
| `رولو_كلينت_هتب_كلينت` | `rolo.client.HttpClient` | دالة |
| `رولو_كلينت_هتب_كلينت_أغلق` | `rolo.client.HttpClient.close` | دالة |
| `رولو_كلينت_هتب_كلينت_ريكويست` | `rolo.client.HttpClient.request` | دالة |
| `رولو_ويبسوكيت_ادابتير_إنشاء_كونيكتيون` | `rolo.websocket.adapter.CreateConnection` | دالة |
| `رولو_ويبسوكيت_ادابتير_اكسيبت_كونيكتيون` | `rolo.websocket.adapter.AcceptConnection` | دالة |
| `رولو_ويبسوكيت_ادابتير_بايتات_ميساج` | `rolo.websocket.adapter.BytesMessage` | دالة |
| `رولو_ويبسوكيت_ادابتير_ميساج` | `rolo.websocket.adapter.Message` | دالة |
| `رولو_ويبسوكيت_ادابتير_نص_ميساج` | `rolo.websocket.adapter.TextMessage` | دالة |
| `رولو_ويبسوكيت_ادابتير_ويب_سوكيت_ادابتير` | `rolo.websocket.adapter.WebSocketAdapter` | دالة |
| `رولو_ويبسوكيت_ادابتير_ويب_سوكيت_ادابتير_أغلق` | `rolo.websocket.adapter.WebSocketAdapter.close` | دالة |
| `رولو_ويبسوكيت_ادابتير_ويب_سوكيت_ادابتير_اكسيبت` | `rolo.websocket.adapter.WebSocketAdapter.accept` | دالة |
| `رولو_ويبسوكيت_ادابتير_ويب_سوكيت_ادابتير_ريجيكت` | `rolo.websocket.adapter.WebSocketAdapter.reject` | دالة |
| `رولو_ويبسوكيت_ادابتير_ويب_سوكيت_ادابتير_ريسيف` | `rolo.websocket.adapter.WebSocketAdapter.receive` | دالة |
| `رولو_ويبسوكيت_ادابتير_ويب_سوكيت_ادابتير_سيند` | `rolo.websocket.adapter.WebSocketAdapter.send` | دالة |
| `رولو_ويبسوكيت_ادابتير_ويب_سوكيت_ليستينير` | `rolo.websocket.adapter.WebSocketListener` | دالة |
| `رولو_ويبسوكيت_ادابتير_يفينت` | `rolo.websocket.adapter.Event` | دالة |
| `رولو_ويبسوكيت_ريكويست_ويب_سوكيت` | `rolo.websocket.request.WebSocket` | دالة |
| `رولو_ويبسوكيت_ريكويست_ويب_سوكيت_أغلق` | `rolo.websocket.request.WebSocket.close` | دالة |
| `رولو_ويبسوكيت_ريكويست_ويب_سوكيت_ريسيف` | `rolo.websocket.request.WebSocket.receive` | دالة |
| `رولو_ويبسوكيت_ريكويست_ويب_سوكيت_ريكويست` | `rolo.websocket.request.WebSocketRequest` | دالة |
| `رولو_ويبسوكيت_ريكويست_ويب_سوكيت_ريكويست_أغلق` | `rolo.websocket.request.WebSocketRequest.close` | دالة |
| `رولو_ويبسوكيت_ريكويست_ويب_سوكيت_ريكويست_اكسيبت` | `rolo.websocket.request.WebSocketRequest.accept` | دالة |
| `رولو_ويبسوكيت_ريكويست_ويب_سوكيت_ريكويست_ريجيكت` | `rolo.websocket.request.WebSocketRequest.reject` | دالة |
| `رولو_ويبسوكيت_ريكويست_ويب_سوكيت_ريكويست_ليستينير` | `rolo.websocket.request.WebSocketRequest.listener` | دالة |
| `رولو_ويبسوكيت_ريكويست_ويب_سوكيت_ريكويست_هل_ريجيكتيد` | `rolo.websocket.request.WebSocketRequest.is_rejected` | دالة |
| `رولو_ويبسوكيت_ريكويست_ويب_سوكيت_ريكويست_هل_وبجراديد` | `rolo.websocket.request.WebSocketRequest.is_upgraded` | دالة |
| `رولو_ويبسوكيت_ريكويست_ويب_سوكيت_سيند` | `rolo.websocket.request.WebSocket.send` | دالة |
| `رولو_ويبسوكيت_يرورس_ويب_سوكيت_بروتوكول_خطأ` | `rolo.websocket.errors.WebSocketProtocolError` | دالة |
| `رولو_ويبسوكيت_يرورس_ويب_سوكيت_خطأ` | `rolo.websocket.errors.WebSocketError` | دالة |
| `رولو_ويبسوكيت_يرورس_ويب_سوكيت_ديسكونيكتيد_خطأ` | `rolo.websocket.errors.WebSocketDisconnectedError` | دالة |
| `رولو_راوتينج_هاندلير_ينابل_بيدانتيك` | `rolo.routing.handler.ENABLE_PYDANTIC` | ثابت |
| `رولو_ريكويست_TYPE_تشيكينج` | `rolo.request.TYPE_CHECKING` | ثابت |
| `رولو_سيرفينج_تويستيد_H2_بريفاك` | `rolo.serving.twisted.H2_PREFACE` | ثابت |
| `رولو_سيرفينج_تويستيد_H2_ينابليد` | `rolo.serving.twisted.H2_ENABLED` | ثابت |
| `رولو_سيرفينج_تويستيد_NOT_DONE_YET` | `rolo.serving.twisted.NOT_DONE_YET` | ثابت |
