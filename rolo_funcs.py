"""مولّد تلقائياً — مكتبة rolo لـ APL.

مكتبة rolo للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rolo، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ROLO_FUNCS = {
    "رولو_اسجي_ASGI_ادابتير": "rolo.asgi.ASGIAdapter",
    "رولو_اسجي_ASGI_ادابتير_إلى_وسجي_ينفيرونمينت": "rolo.asgi.ASGIAdapter.to_wsgi_environment",
    "رولو_اسجي_ASGI_ادابتير_إلى_ويبسوكيت_ينفيرونمينت": "rolo.asgi.ASGIAdapter.to_websocket_environment",
    "رولو_اسجي_ASGI_ادابتير_هاندل_ليفيسبان": "rolo.asgi.ASGIAdapter.handle_lifespan",
    "رولو_اسجي_ASGI_ادابتير_هاندل_هتب": "rolo.asgi.ASGIAdapter.handle_http",
    "رولو_اسجي_ASGI_ادابتير_هاندل_ويبسوكيت": "rolo.asgi.ASGIAdapter.handle_websocket",
    "رولو_اسجي_ASGI_ليفيسبان_ليستينير": "rolo.asgi.ASGILifespanListener",
    "رولو_اسجي_ASGI_ليفيسبان_ليستينير_عند_ستارتوب": "rolo.asgi.ASGILifespanListener.on_startup",
    "رولو_اسجي_ASGI_ليفيسبان_ليستينير_عند_شوتدون": "rolo.asgi.ASGILifespanListener.on_shutdown",
    "رولو_اسجي_ASGI_ويب_سوكيت_ادابتير": "rolo.asgi.ASGIWebSocketAdapter",
    "رولو_اسجي_ASGI_ويب_سوكيت_ادابتير_أغلق": "rolo.asgi.ASGIWebSocketAdapter.close",
    "رولو_اسجي_ASGI_ويب_سوكيت_ادابتير_اسجي_ريسيف": "rolo.asgi.ASGIWebSocketAdapter.asgi_receive",
    "رولو_اسجي_ASGI_ويب_سوكيت_ادابتير_اسجي_ريسيف_اسينك": "rolo.asgi.ASGIWebSocketAdapter.asgi_receive_async",
    "رولو_اسجي_ASGI_ويب_سوكيت_ادابتير_اسجي_سيند": "rolo.asgi.ASGIWebSocketAdapter.asgi_send",
    "رولو_اسجي_ASGI_ويب_سوكيت_ادابتير_اسجي_سيند_اسينك": "rolo.asgi.ASGIWebSocketAdapter.asgi_send_async",
    "رولو_اسجي_ASGI_ويب_سوكيت_ادابتير_اكسيبت": "rolo.asgi.ASGIWebSocketAdapter.accept",
    "رولو_اسجي_ASGI_ويب_سوكيت_ادابتير_انتظار_كلوسيد": "rolo.asgi.ASGIWebSocketAdapter.wait_closed",
    "رولو_اسجي_ASGI_ويب_سوكيت_ادابتير_ريجيكت": "rolo.asgi.ASGIWebSocketAdapter.reject",
    "رولو_اسجي_ASGI_ويب_سوكيت_ادابتير_ريسيف": "rolo.asgi.ASGIWebSocketAdapter.receive",
    "رولو_اسجي_ASGI_ويب_سوكيت_ادابتير_سيند": "rolo.asgi.ASGIWebSocketAdapter.send",
    "رولو_اسجي_إنشاء_وسجي_ينبوت": "rolo.asgi.create_wsgi_input",
    "رولو_اسجي_بوبولات_وسجي_ينفيرونمينت": "rolo.asgi.populate_wsgi_environment",
    "رولو_اسجي_راو_HTTP_ريكويست_يفينت_تدفق_ادابتير": "rolo.asgi.RawHTTPRequestEventStreamAdapter",
    "رولو_اسجي_راو_HTTP_ريكويست_يفينت_تدفق_ادابتير_ريدابل": "rolo.asgi.RawHTTPRequestEventStreamAdapter.readable",
    "رولو_اسجي_راو_HTTP_ريكويست_يفينت_تدفق_ادابتير_ريدينتو": "rolo.asgi.RawHTTPRequestEventStreamAdapter.readinto",
    "رولو_اسجي_وسجي_بدء_ريسبونس": "rolo.asgi.WsgiStartResponse",
    "رولو_اسجي_وسجي_بدء_ريسبونس_أغلق": "rolo.asgi.WsgiStartResponse.close",
    "رولو_اسجي_وسجي_بدء_ريسبونس_اكتب": "rolo.asgi.WsgiStartResponse.write",
    "رولو_اسجي_وسجي_بدء_ريسبونس_اكتب_تزامن": "rolo.asgi.WsgiStartResponse.write_sync",
    "رولو_اسجي_وسجي_بدء_ريسبونس_بدء_ريسبونس_تزامن": "rolo.asgi.WsgiStartResponse.start_response_sync",
    "رولو_بروكسي_بروكسي": "rolo.proxy.Proxy",
    "رولو_بروكسي_بروكسي_أغلق": "rolo.proxy.Proxy.close",
    "رولو_بروكسي_بروكسي_ريكويست": "rolo.proxy.Proxy.request",
    "رولو_بروكسي_بروكسي_فوروارد": "rolo.proxy.Proxy.forward",
    "رولو_بروكسي_بروكسي_هاندلير": "rolo.proxy.ProxyHandler",
    "رولو_بروكسي_بروكسي_هاندلير_أغلق": "rolo.proxy.ProxyHandler.close",
    "رولو_بروكسي_فوروارد": "rolo.proxy.forward",
    "رولو_جاتيوي_اسجي_اسجي_جاتيوي": "rolo.gateway.asgi.AsgiGateway",
    "رولو_جاتيوي_اسجي_اسجي_جاتيوي_أغلق": "rolo.gateway.asgi.AsgiGateway.close",
    "رولو_جاتيوي_جاتيوي_جاتيوي": "rolo.gateway.gateway.Gateway",
    "رولو_جاتيوي_جاتيوي_جاتيوي_اكسيبت": "rolo.gateway.gateway.Gateway.accept",
    "رولو_جاتيوي_جاتيوي_جاتيوي_بروسيس": "rolo.gateway.gateway.Gateway.process",
    "رولو_جاتيوي_جاتيوي_جاتيوي_جديد_سلسلة": "rolo.gateway.gateway.Gateway.new_chain",
    "رولو_جاتيوي_سلسلة_استثناء_هاندلير": "rolo.gateway.chain.ExceptionHandler",
    "رولو_جاتيوي_سلسلة_استدعاء_ساف": "rolo.gateway.chain.call_safe",
    "رولو_جاتيوي_سلسلة_ريكويست_كونتيكست": "rolo.gateway.chain.RequestContext",
    "رولو_جاتيوي_سلسلة_ريكويست_كونتيكست_جلب": "rolo.gateway.chain.RequestContext.get",
    "رولو_جاتيوي_سلسلة_كومبوسيت_استثناء_هاندلير": "rolo.gateway.chain.CompositeExceptionHandler",
    "رولو_جاتيوي_سلسلة_كومبوسيت_استثناء_هاندلير_ألحق": "rolo.gateway.chain.CompositeExceptionHandler.append",
    "رولو_جاتيوي_سلسلة_كومبوسيت_استثناء_هاندلير_احذف": "rolo.gateway.chain.CompositeExceptionHandler.remove",
    "رولو_جاتيوي_سلسلة_كومبوسيت_ريسبونس_هاندلير": "rolo.gateway.chain.CompositeResponseHandler",
    "رولو_جاتيوي_سلسلة_كومبوسيت_فيناليزير": "rolo.gateway.chain.CompositeFinalizer",
    "رولو_جاتيوي_سلسلة_كومبوسيت_هاندلير": "rolo.gateway.chain.CompositeHandler",
    "رولو_جاتيوي_سلسلة_كومبوسيت_هاندلير_ألحق": "rolo.gateway.chain.CompositeHandler.append",
    "رولو_جاتيوي_سلسلة_كومبوسيت_هاندلير_احذف": "rolo.gateway.chain.CompositeHandler.remove",
    "رولو_جاتيوي_سلسلة_هاندلير": "rolo.gateway.chain.Handler",
    "رولو_جاتيوي_سلسلة_هاندلير_سلسلة": "rolo.gateway.chain.HandlerChain",
    "رولو_جاتيوي_سلسلة_هاندلير_سلسلة_إيقاف": "rolo.gateway.chain.HandlerChain.stop",
    "رولو_جاتيوي_سلسلة_هاندلير_سلسلة_تيرمينات": "rolo.gateway.chain.HandlerChain.terminate",
    "رولو_جاتيوي_سلسلة_هاندلير_سلسلة_ثرو": "rolo.gateway.chain.HandlerChain.throw",
    "رولو_جاتيوي_سلسلة_هاندلير_سلسلة_ريسبوند": "rolo.gateway.chain.HandlerChain.respond",
    "رولو_جاتيوي_سلسلة_هاندلير_سلسلة_هاندل": "rolo.gateway.chain.HandlerChain.handle",
    "رولو_جاتيوي_هاندليرس_راوتير_هاندلير": "rolo.gateway.handlers.RouterHandler",
    "رولو_جاتيوي_هاندليرس_ويركزيوج_استثناء_هاندلير": "rolo.gateway.handlers.WerkzeugExceptionHandler",
    "رولو_جاتيوي_هاندليرس_يمبتي_ريسبونس_هاندلير": "rolo.gateway.handlers.EmptyResponseHandler",
    "رولو_جاتيوي_هاندليرس_يمبتي_ريسبونس_هاندلير_بوبولات_افتراضي_ريسبونس": "rolo.gateway.handlers.EmptyResponseHandler.populate_default_response",
    "رولو_جاتيوي_هاندليرس_يمبتي_ريسبونس_هاندلير_هل_يمبتي_ريسبونس": "rolo.gateway.handlers.EmptyResponseHandler.is_empty_response",
    "رولو_جاتيوي_وسجي_وسجي_جاتيوي": "rolo.gateway.wsgi.WsgiGateway",
    "رولو_راوتينج_بيدانتيك_بيدانتيك_هاندلير_ديسباتشير": "rolo.routing.pydantic.PydanticHandlerDispatcher",
    "رولو_راوتينج_بيدانتيك_بيدانتيك_هاندلير_ديسباتشير_بوبولات_ريسبونس": "rolo.routing.pydantic.PydanticHandlerDispatcher.populate_response",
    "رولو_راوتينج_بيدانتيك_بيدانتيك_هاندلير_ديسباتشير_ينفوك_يندبوينت": "rolo.routing.pydantic.PydanticHandlerDispatcher.invoke_endpoint",
    "رولو_راوتينج_راوتير_استدعاء_يندبوينت": "rolo.routing.router.call_endpoint",
    "رولو_راوتينج_راوتير_ديسباتشير": "rolo.routing.router.Dispatcher",
    "رولو_راوتينج_راوتير_راوت": "rolo.routing.router.route",
    "رولو_راوتينج_راوتير_راوتير": "rolo.routing.router.Router",
    "رولو_راوتينج_راوتير_راوتير_أضف": "rolo.routing.router.Router.add",
    "رولو_راوتينج_راوتير_راوتير_أضف_رول": "rolo.routing.router.Router.add_rule",
    "رولو_راوتينج_راوتير_راوتير_احذف": "rolo.routing.router.Router.remove",
    "رولو_راوتينج_راوتير_راوتير_ديسباتش": "rolo.routing.router.Router.dispatch",
    "رولو_راوتينج_راوتير_راوتير_راوت": "rolo.routing.router.Router.route",
    "رولو_راوتينج_راوتير_راوتير_وسجي": "rolo.routing.router.Router.wsgi",
    "رولو_راوتينج_روليس_رول_ادابتير": "rolo.routing.rules.RuleAdapter",
    "رولو_راوتينج_روليس_رول_ادابتير_جلب_روليس": "rolo.routing.rules.RuleAdapter.get_rules",
    "رولو_راوتينج_روليس_رول_جمّع": "rolo.routing.rules.RuleGroup",
    "رولو_راوتينج_روليس_رول_جمّع_جلب_روليس": "rolo.routing.rules.RuleGroup.get_rules",
    "رولو_راوتينج_روليس_ويث_هوست": "rolo.routing.rules.WithHost",
    "رولو_راوتينج_روليس_ويث_هوست_جلب_روليس": "rolo.routing.rules.WithHost.get_rules",
    "رولو_راوتينج_ريساورك_ريساورك": "rolo.routing.resource.Resource",
    "رولو_راوتينج_ريساورك_ريساورك_2": "rolo.routing.resource.resource",
    "رولو_راوتينج_ريساورك_ريساورك_جلب_روليس": "rolo.routing.resource.Resource.get_rules",
    "رولو_راوتينج_كونفيرتير_بورت_كونفيرتير": "rolo.routing.converter.PortConverter",
    "رولو_راوتينج_كونفيرتير_بورت_كونفيرتير_إلى_بيثون": "rolo.routing.converter.PortConverter.to_python",
    "رولو_راوتينج_كونفيرتير_ريجيكس_كونفيرتير": "rolo.routing.converter.RegexConverter",
    "رولو_راوتينج_هاندلير_هاندلير": "rolo.routing.handler.Handler",
    "رولو_راوتينج_هاندلير_هاندلير_ديسباتشير": "rolo.routing.handler.HandlerDispatcher",
    "رولو_راوتينج_هاندلير_هاندلير_ديسباتشير_2": "rolo.routing.handler.handler_dispatcher",
    "رولو_راوتينج_هاندلير_هاندلير_ديسباتشير_إلى_ريسبونس": "rolo.routing.handler.HandlerDispatcher.to_response",
    "رولو_راوتينج_هاندلير_هاندلير_ديسباتشير_بوبولات_ريسبونس": "rolo.routing.handler.HandlerDispatcher.populate_response",
    "رولو_راوتينج_هاندلير_هاندلير_ديسباتشير_ينفوك_يندبوينت": "rolo.routing.handler.HandlerDispatcher.invoke_endpoint",
    "رولو_ريسبونس_ريسبونس": "rolo.response.Response",
    "رولو_ريسبونس_ريسبونس_إلى_ريدونلي_ريسبونس_قاموس": "rolo.response.Response.to_readonly_response_dict",
    "رولو_ريسبونس_ريسبونس_حدّث_فروم": "rolo.response.Response.update_from",
    "رولو_ريسبونس_ريسبونس_ضبط_جسون": "rolo.response.Response.set_json",
    "رولو_ريسبونس_ريسبونس_ضبط_ريسبونس": "rolo.response.Response.set_response",
    "رولو_ريسبونس_ريسبونس_فور_جسون": "rolo.response.Response.for_json",
    "رولو_ريسبونس_ريسبونس_فور_ريساورك": "rolo.response.Response.for_resource",
    "رولو_ريكويست_جلب_راو_أساس_ورل": "rolo.request.get_raw_base_url",
    "رولو_ريكويست_جلب_راو_كورينت_ورل": "rolo.request.get_raw_current_url",
    "رولو_ريكويست_جلب_راو_مسار": "rolo.request.get_raw_path",
    "رولو_ريكويست_جلب_فول_راو_مسار": "rolo.request.get_full_raw_path",
    "رولو_ريكويست_دومي_وسجي_ينفيرونمينت": "rolo.request.dummy_wsgi_environment",
    "رولو_ريكويست_ريستور_بيلود": "rolo.request.restore_payload",
    "رولو_ريكويست_ريكويست": "rolo.request.Request",
    "رولو_ريكويست_ريكويست_ابليكاتيون": "rolo.request.Request.application",
    "رولو_ريكويست_ضبط_ينفيرونمينت_هيديرس": "rolo.request.set_environment_headers",
    "رولو_سيرفينج_تويستيد_إلى_فلات_هيدير_قائمة": "rolo.serving.twisted.to_flat_header_list",
    "رولو_سيرفينج_تويستيد_إلى_ويبسوكيت_ينفيرونمينت": "rolo.serving.twisted.to_websocket_environment",
    "رولو_سيرفينج_تويستيد_بريور_كنوليدج_HTTP_تشانيل_بروتوكول": "rolo.serving.twisted.PriorKnowledgeHTTPChannelProtocol",
    "رولو_سيرفينج_تويستيد_بريور_كنوليدج_HTTP_تشانيل_بروتوكول_بيانات_ريسيفيد": "rolo.serving.twisted.PriorKnowledgeHTTPChannelProtocol.dataReceived",
    "رولو_سيرفينج_تويستيد_تويستيد_جاتيوي": "rolo.serving.twisted.TwistedGateway",
    "رولو_سيرفينج_تويستيد_تويستيد_ريكويست_ادابتير": "rolo.serving.twisted.TwistedRequestAdapter",
    "رولو_سيرفينج_تويستيد_تويستيد_ريكويست_هيدير_ادابتير": "rolo.serving.twisted.TwistedRequestHeaderAdapter",
    "رولو_سيرفينج_تويستيد_تويستيد_ريكويست_هيدير_ادابتير_احذف_هيدير": "rolo.serving.twisted.TwistedRequestHeaderAdapter.removeHeader",
    "رولو_سيرفينج_تويستيد_تويستيد_ريكويست_هيدير_ادابتير_ريميمبير_هيدير_كاسينج": "rolo.serving.twisted.TwistedRequestHeaderAdapter.rememberHeaderCasing",
    "رولو_سيرفينج_تويستيد_تويستيد_ريكويست_هيدير_ادابتير_ضبط_راو_هيديرس": "rolo.serving.twisted.TwistedRequestHeaderAdapter.setRawHeaders",
    "رولو_سيرفينج_تويستيد_تويستيد_هيدير_ادابتير": "rolo.serving.twisted.TwistedHeaderAdapter",
    "رولو_سيرفينج_تويستيد_تويستيد_هيدير_ادابتير_جلب_كل_راو_هيديرس": "rolo.serving.twisted.TwistedHeaderAdapter.getAllRawHeaders",
    "رولو_سيرفينج_تويستيد_تويستيد_هيدير_ادابتير_ريميمبير_هيدير_كاسينج": "rolo.serving.twisted.TwistedHeaderAdapter.rememberHeaderCasing",
    "رولو_سيرفينج_تويستيد_تويستيد_ويب_سوكيت_ادابتير": "rolo.serving.twisted.TwistedWebSocketAdapter",
    "رولو_سيرفينج_تويستيد_تويستيد_ويب_سوكيت_ادابتير_أغلق": "rolo.serving.twisted.TwistedWebSocketAdapter.close",
    "رولو_سيرفينج_تويستيد_تويستيد_ويب_سوكيت_ادابتير_اكسيبت": "rolo.serving.twisted.TwistedWebSocketAdapter.accept",
    "رولو_سيرفينج_تويستيد_تويستيد_ويب_سوكيت_ادابتير_ريجيكت": "rolo.serving.twisted.TwistedWebSocketAdapter.reject",
    "رولو_سيرفينج_تويستيد_تويستيد_ويب_سوكيت_ادابتير_ريسيف": "rolo.serving.twisted.TwistedWebSocketAdapter.receive",
    "رولو_سيرفينج_تويستيد_تويستيد_ويب_سوكيت_ادابتير_سيند": "rolo.serving.twisted.TwistedWebSocketAdapter.send",
    "رولو_سيرفينج_تويستيد_جاتيوي_ريساورك": "rolo.serving.twisted.GatewayResource",
    "رولو_سيرفينج_تويستيد_حدّث_وسجي_ينفيرونمينت": "rolo.serving.twisted.update_wsgi_environment",
    "رولو_سيرفينج_تويستيد_هيدير_بريسيرفينج_HTTP_تشانيل": "rolo.serving.twisted.HeaderPreservingHTTPChannel",
    "رولو_سيرفينج_تويستيد_هيدير_بريسيرفينج_HTTP_تشانيل_اكتب_هيديرس": "rolo.serving.twisted.HeaderPreservingHTTPChannel.writeHeaders",
    "رولو_سيرفينج_تويستيد_هيدير_بريسيرفينج_HTTP_تشانيل_بروتوكول_فاكتوري": "rolo.serving.twisted.HeaderPreservingHTTPChannel.protocol_factory",
    "رولو_سيرفينج_تويستيد_هيدير_بريسيرفينج_HTTP_تشانيل_هل_سيكور": "rolo.serving.twisted.HeaderPreservingHTTPChannel.isSecure",
    "رولو_سيرفينج_تويستيد_هيدير_بريسيرفينج_HTTP_تشانيل_هيدير_ريسيفيد": "rolo.serving.twisted.HeaderPreservingHTTPChannel.headerReceived",
    "رولو_سيرفينج_تويستيد_هيدير_بريسيرفينج_WSGI_ريساورك": "rolo.serving.twisted.HeaderPreservingWSGIResource",
    "رولو_سيرفينج_تويستيد_هيدير_بريسيرفينج_WSGI_ريساورك_ريندير": "rolo.serving.twisted.HeaderPreservingWSGIResource.render",
    "رولو_سيرفينج_تويستيد_هيدير_بريسيرفينج_WSGI_ريسبونس": "rolo.serving.twisted.HeaderPreservingWSGIResponse",
    "رولو_سيرفينج_تويستيد_هيدير_بريسيرفينج_WSGI_ريسبونس_بدء_ريسبونس": "rolo.serving.twisted.HeaderPreservingWSGIResponse.startResponse",
    "رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل": "rolo.serving.twisted.WebSocketChannel",
    "رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل_أغلق": "rolo.serving.twisted.WebSocketChannel.close",
    "رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل_إيقاف_برودوسينج": "rolo.serving.twisted.WebSocketChannel.stopProducing",
    "رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل_باوس_برودوسينج": "rolo.serving.twisted.WebSocketChannel.pauseProducing",
    "رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل_بيانات_ريسيفيد": "rolo.serving.twisted.WebSocketChannel.dataReceived",
    "رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل_ريسوم_برودوسينج": "rolo.serving.twisted.WebSocketChannel.resumeProducing",
    "رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل_كونيكتيون_لوست": "rolo.serving.twisted.WebSocketChannel.connectionLost",
    "رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل_وس_أغلق": "rolo.serving.twisted.WebSocketChannel.wsClose",
    "رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل_وس_ريجيكت": "rolo.serving.twisted.WebSocketChannel.wsReject",
    "رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل_وس_سيند": "rolo.serving.twisted.WebSocketChannel.wsSend",
    "رولو_سيرفينج_تويستيد_ويب_سوكيت_تشانيل_ينيتيات_وبجراد": "rolo.serving.twisted.WebSocketChannel.initiateUpgrade",
    "رولو_سيرفينج_تويستيد_ويبسوكيت_ريساورك_مزخرف": "rolo.serving.twisted.WebsocketResourceDecorator",
    "رولو_سيرفينج_تويستيد_ويبسوكيت_ريساورك_مزخرف_ريندير": "rolo.serving.twisted.WebsocketResourceDecorator.render",
    "رولو_كلينت_سيمبل_ريكويستس_كلينت": "rolo.client.SimpleRequestsClient",
    "رولو_كلينت_سيمبل_ريكويستس_كلينت_أغلق": "rolo.client.SimpleRequestsClient.close",
    "رولو_كلينت_سيمبل_ريكويستس_كلينت_ريكويست": "rolo.client.SimpleRequestsClient.request",
    "رولو_كلينت_ماك_ريكويست": "rolo.client.make_request",
    "رولو_كلينت_هتب_كلينت": "rolo.client.HttpClient",
    "رولو_كلينت_هتب_كلينت_أغلق": "rolo.client.HttpClient.close",
    "رولو_كلينت_هتب_كلينت_ريكويست": "rolo.client.HttpClient.request",
    "رولو_ويبسوكيت_ادابتير_إنشاء_كونيكتيون": "rolo.websocket.adapter.CreateConnection",
    "رولو_ويبسوكيت_ادابتير_اكسيبت_كونيكتيون": "rolo.websocket.adapter.AcceptConnection",
    "رولو_ويبسوكيت_ادابتير_بايتات_ميساج": "rolo.websocket.adapter.BytesMessage",
    "رولو_ويبسوكيت_ادابتير_ميساج": "rolo.websocket.adapter.Message",
    "رولو_ويبسوكيت_ادابتير_نص_ميساج": "rolo.websocket.adapter.TextMessage",
    "رولو_ويبسوكيت_ادابتير_ويب_سوكيت_ادابتير": "rolo.websocket.adapter.WebSocketAdapter",
    "رولو_ويبسوكيت_ادابتير_ويب_سوكيت_ادابتير_أغلق": "rolo.websocket.adapter.WebSocketAdapter.close",
    "رولو_ويبسوكيت_ادابتير_ويب_سوكيت_ادابتير_اكسيبت": "rolo.websocket.adapter.WebSocketAdapter.accept",
    "رولو_ويبسوكيت_ادابتير_ويب_سوكيت_ادابتير_ريجيكت": "rolo.websocket.adapter.WebSocketAdapter.reject",
    "رولو_ويبسوكيت_ادابتير_ويب_سوكيت_ادابتير_ريسيف": "rolo.websocket.adapter.WebSocketAdapter.receive",
    "رولو_ويبسوكيت_ادابتير_ويب_سوكيت_ادابتير_سيند": "rolo.websocket.adapter.WebSocketAdapter.send",
    "رولو_ويبسوكيت_ادابتير_ويب_سوكيت_ليستينير": "rolo.websocket.adapter.WebSocketListener",
    "رولو_ويبسوكيت_ادابتير_يفينت": "rolo.websocket.adapter.Event",
    "رولو_ويبسوكيت_ريكويست_ويب_سوكيت": "rolo.websocket.request.WebSocket",
    "رولو_ويبسوكيت_ريكويست_ويب_سوكيت_أغلق": "rolo.websocket.request.WebSocket.close",
    "رولو_ويبسوكيت_ريكويست_ويب_سوكيت_ريسيف": "rolo.websocket.request.WebSocket.receive",
    "رولو_ويبسوكيت_ريكويست_ويب_سوكيت_ريكويست": "rolo.websocket.request.WebSocketRequest",
    "رولو_ويبسوكيت_ريكويست_ويب_سوكيت_ريكويست_أغلق": "rolo.websocket.request.WebSocketRequest.close",
    "رولو_ويبسوكيت_ريكويست_ويب_سوكيت_ريكويست_اكسيبت": "rolo.websocket.request.WebSocketRequest.accept",
    "رولو_ويبسوكيت_ريكويست_ويب_سوكيت_ريكويست_ريجيكت": "rolo.websocket.request.WebSocketRequest.reject",
    "رولو_ويبسوكيت_ريكويست_ويب_سوكيت_ريكويست_ليستينير": "rolo.websocket.request.WebSocketRequest.listener",
    "رولو_ويبسوكيت_ريكويست_ويب_سوكيت_ريكويست_هل_ريجيكتيد": "rolo.websocket.request.WebSocketRequest.is_rejected",
    "رولو_ويبسوكيت_ريكويست_ويب_سوكيت_ريكويست_هل_وبجراديد": "rolo.websocket.request.WebSocketRequest.is_upgraded",
    "رولو_ويبسوكيت_ريكويست_ويب_سوكيت_سيند": "rolo.websocket.request.WebSocket.send",
    "رولو_ويبسوكيت_يرورس_ويب_سوكيت_بروتوكول_خطأ": "rolo.websocket.errors.WebSocketProtocolError",
    "رولو_ويبسوكيت_يرورس_ويب_سوكيت_خطأ": "rolo.websocket.errors.WebSocketError",
    "رولو_ويبسوكيت_يرورس_ويب_سوكيت_ديسكونيكتيد_خطأ": "rolo.websocket.errors.WebSocketDisconnectedError",
}

ROLO_CONSTS = {
    "رولو_راوتينج_هاندلير_ينابل_بيدانتيك": "rolo.routing.handler.ENABLE_PYDANTIC",
    "رولو_ريكويست_TYPE_تشيكينج": "rolo.request.TYPE_CHECKING",
    "رولو_سيرفينج_تويستيد_H2_بريفاك": "rolo.serving.twisted.H2_PREFACE",
    "رولو_سيرفينج_تويستيد_H2_ينابليد": "rolo.serving.twisted.H2_ENABLED",
    "رولو_سيرفينج_تويستيد_NOT_DONE_YET": "rolo.serving.twisted.NOT_DONE_YET",
}

IMPORT_MODULES = ['rolo', 'rolo.asgi', 'rolo.client', 'rolo.gateway.asgi', 'rolo.gateway.chain', 'rolo.gateway.gateway', 'rolo.gateway.handlers', 'rolo.gateway.wsgi', 'rolo.proxy', 'rolo.request', 'rolo.response', 'rolo.routing.converter', 'rolo.routing.handler', 'rolo.routing.pydantic', 'rolo.routing.resource', 'rolo.routing.router', 'rolo.routing.rules', 'rolo.serving.twisted', 'rolo.websocket.adapter', 'rolo.websocket.errors', 'rolo.websocket.request']
IMPORT_CHECK = r"(?<![\w.])(?:rolo)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ROLO_HELP = [
    "# rolo - مكتبة rolo للغة APL",
]

_ROLO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rolo_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ROLO_CONSTS:
        return ROLO_CONSTS[word]
    if word in ROLO_FUNCS:
        return ROLO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ROLO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ROLO_TOKEN.sub(_rolo_replace, text)
