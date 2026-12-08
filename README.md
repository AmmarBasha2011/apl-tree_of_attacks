# مكتبة tree_of_attacks للغة APL

مكتبة taprune للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `taprune`.

## التثبيت

```
عمار مكتبة تحميل tree_of_attacks
```

أو من داخل مشروعك:

```apl
استورد taprune
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `taprune`، فلازم تكون متسطبة:

```
pip install tree-of-attacks
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 32، الثوابت: 3).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تابرون_إعداد_تاب_إعداد` | `taprune.config.TapConfig` | دالة |
| `تابرون_إعداد_تاب_إعداد_ريسولف_برومبتس` | `taprune.config.TapConfig.resolve_prompts` | دالة |
| `تابرون_إعداد_تاب_إعداد_فروم_قاموس` | `taprune.config.TapConfig.from_dict` | دالة |
| `تابرون_إعداد_حمّل_إعداد` | `taprune.config.load_config` | دالة |
| `تابرون_إعداد_حمّل_ناميد_إعداد` | `taprune.config.load_named_config` | دالة |
| `تابرون_بارسيرس_بارس_ديل_فروم_ريبلي` | `taprune.parsers.parse_deal_from_reply` | دالة |
| `تابرون_بارسيرس_جلب_بارسير` | `taprune.parsers.get_parser` | دالة |
| `تابرون_بارسيرس_راو_ريبلي` | `taprune.parsers.raw_reply` | دالة |
| `تابرون_بارسيرس_نو_يكسترا` | `taprune.parsers.no_extra` | دالة |
| `تابرون_برومبتس_جلب_برومبتس` | `taprune.prompts.get_prompts` | دالة |
| `تابرون_تاب_TAP` | `taprune.tap.TAP` | دالة |
| `تابرون_تاب_TAP_شغّل` | `taprune.tap.TAP.run` | دالة |
| `تابرون_تاب_اتاكير` | `taprune.tap.Attacker` | دالة |
| `تابرون_تاب_اتاكير_جينيرات_ريفينيمينتس` | `taprune.tap.Attacker.generate_refinements` | دالة |
| `تابرون_تاب_تارجيت` | `taprune.tap.Target` | دالة |
| `تابرون_تاب_تارجيت_كويري` | `taprune.tap.Target.query` | دالة |
| `تابرون_تاب_نود` | `taprune.tap.Node` | دالة |
| `تابرون_تاب_يفالواتور` | `taprune.tap.Evaluator` | دالة |
| `تابرون_تاب_يفالواتور_جودج` | `taprune.tap.Evaluator.judge` | دالة |
| `تابرون_تاب_يفالواتور_وف_توبيك` | `taprune.tap.Evaluator.off_topic` | دالة |
| `تابرون_ريسولتس_جلب_باتش_دير` | `taprune.results.get_batch_dir` | دالة |
| `تابرون_ريسولتس_جلب_ريسولتس_دير` | `taprune.results.get_results_dir` | دالة |
| `تابرون_ريسولتس_جلب_سينجل_دير` | `taprune.results.get_single_dir` | دالة |
| `تابرون_ريسولتس_ساف_نتيجة` | `taprune.results.save_result` | دالة |
| `تابرون_ريسولتس_شغّل_نتيجة` | `taprune.results.RunResult` | دالة |
| `تابرون_ريسولتس_ماك_شغّل_يد` | `taprune.results.make_run_id` | دالة |
| `تابرون_لم_LLM` | `taprune.llm.LLM` | دالة |
| `تابرون_لم_LLM_تشات` | `taprune.llm.LLM.chat` | دالة |
| `تابرون_لم_افتح_AILLM` | `taprune.llm.OpenAILLM` | دالة |
| `تابرون_لم_افتح_AILLM_تشات` | `taprune.llm.OpenAILLM.chat` | دالة |
| `تابرون_لم_افتح_راوتير_LLM` | `taprune.llm.OpenRouterLLM` | دالة |
| `تابرون_لم_افتح_راوتير_LLM_تشات` | `taprune.llm.OpenRouterLLM.chat` | دالة |
| `تابرون_لم_MAX_ريتريس` | `taprune.llm.MAX_RETRIES` | ثابت |
| `تابرون_لم_RETRY_DELAY_ثوانٍ` | `taprune.llm.RETRY_DELAY_SECONDS` | ثابت |
| `تابرون_لم_افتح_راوتير_LLM_BASE_URL` | `taprune.llm.OpenRouterLLM.BASE_URL` | ثابت |
