# Original plan

This is the first version of the plan, as it was written, in Arabic and English. The other files in `docs/` build on it.

---

XNoob is an
AI-Powered Intelligent Text Correction, Rewriting & User-Style Modeling Tool
" Promoting Ai intelligence, and human stupidity :) "

## 1.1 Product Vision of our project

يعمل على تحديد وتصحيح
الاخطاء الكتابية:
Grammar (الأخطاء النحوية)
Misspelling (الأخطاء الإملائية)
Logic and information Errors (الأخطاء المنطقية، التناقض، عدم الترابط):

التصحيح الذكي: لا يكتفي بالقواعد النحوية والإملائية، بل يفحص التناقضات المنطقية والمعلوماتية.

Inconsistency (عدم الاتساق في الأسلوب أو الفكرة)
ويعمل التطبيق على تعلم أسلوب كتابة المستخدم (Writing Pattern Learning)

الحفاظ على الأسلوب الشخصي: أهم نقطة قوة. الأداة تتعلم وتقلد أسلوبك، فلا يشعر القارئ أن "روبوتاً" كتب النص.

التطبيق سيكون Multi-platform :
Mobile App
Web Extension
Custom Keyboard
Floating Bubble (Accessibility)
الخصوصية: سياسة واضحة وتقنيات لإخفاء الهوية (Anonymization & Randomization) للبيانات المستخدمة في التدريب.

## 1.2 Strategic Goals (Across 4 Quarters)

**Q1 – Foundation & Research**

Non-technical
- دراسة السوق والمنافسين.
- تحديد الـ personas و use cases.
- تصميم UI/UX الأولي.

Technical
- بناء نموذج أولي لـ Grammar Engine.
- تطوير Text Processing Pipeline.
- دراسة طرق User Style Learning (NLP Embedding + Behavioral Modeling).
- تأسيس بنية التطبيق (Architecture planning).
- دمج LLM-based rewriting model.
- تطوير User Style Embedding Module.

**Q2 – AI Integration & Core Functionality**
- دمج نموذج إعادة الصياغة (LLM Rewriting Model)
- بناء Text Correction Engine
- بناء Logical Error Detection Model
- بناء Informational Error Module
- تطوير النسخة الأولى من Android ونسخة Web بسيطة
- إعداد Privacy Policy شاملة للبيانات

**Q3 – Multi-platform Release + UX Enhancements**
- إطلاق iOS version
- إطلاق Browser Extension
- تطوير Keyboard Integration
- تطوير Floating Bubble باستخدام Accessibility API
- تحسين الدقة في المنطق والمعلومات
- تحسين تجربة المستخدم عبر Feedback من Beta Testing

**Q4 – Advanced AI Features + Business Integration**
- Offline small AI model
- إضافة Smart Tone Control (formal, casual… using user-style baseline).
- بناء API للـ B2B integrations (corporates, content teams).
- Partnerships + Monetization Strategy

## Release Plan

(Each Release contains scope, timeline, key features)

### Release 1.0 – Core Release (8 Weeks)

Scope (What will this version deliver?)
- أساس التطبيق
- التصحيح اللغوي والإملائي
- إعادة صياغة أساسية
- تعلم بسيط لأسلوب الكتابة
- اكتشاف أولي للأخطاء المنطقية
- اكتشاف أولي للمعلومات غير الدقيقة

Timeline
- 8 أسابيع (مقسّمة إلى 4 Sprints)

Key Features (Simple Descriptions)

Grammar Correction
- يصحّح تراكيب الجملة
- يكشف الأخطاء النحوية الشائعة

Spell Checking
- يكتشف الأخطاء الإملائية
- يقترح تصحيحات فورية

Basic Rewriting + User Style Learning v1
- يعيد كتابة النص بطريقة أقرب لأسلوب المستخدم
- يتعلم الجمل والعبارات المتكررة عند المستخدم

Logical Error Detection v1
- يكتشف الجمل المتناقضة
- يكشف القفزات المفاجئة في الفكرة

Information Check v1
- يحدد المعلومات الغامضة أو غير المدعومة
- يعطي بدائل عامة (بدون بحث مباشر)

Privacy: Local Storage + Randomization
- تخزين بيانات الأسلوب محليًا فقط
- دون إنشاء Profile قابل للتتبع

---

### Release 1.5 – Multi-platform Release (6 Weeks)

Scope
- توفير أدوات استخدام التطبيق على أكثر من منصة
- تحسين Accuracy في المنطق والمعلومات

Key Features
- إصدار iOS
- Chrome/Edge Extension
- Floating Bubble (بدون تغيير الكيبورد)
- Writing Sync عبر الأجهزة (encrypted)
- تحسين Informational Correction (اقتراح معلومات أفضل)
- تحسين Logical Correction (Analytical flow checking)

### Release 2.0 – Advanced AI Release (10 Weeks)

Scope
- ميزات AI متقدمة
- أدوات للشركات
- Keyboard Integration كامل

Key Features
- Tone Control (رسمي – ودي – احترافي – بسيط)
- Full Logical Analysis
  - اكتشاف المغالطات المنطقية
  - تحليل ترابط الأفكار
- Enhanced Informational Accuracy
  - نموذج معلوماتي مبني على Knowledge Graph
- IME Keyboard Integration
- Cloud Backup (Encrypted)
- دعم لغات متعددة
- Business API

## 3. Sprint Plan (8 Weeks for Release 1.0)

(Each sprint clearly shows what happens)

### Sprint 1 – Foundation & Architecture (Week 1–2)

Objective: تجهيز كل أساسات المشروع

Deliverables
- Requirements Document
- UI Wireframes
- System Architecture
- Grammar + Spell Baseline

What Happens?
- إعداد Git + DevOps
- بناء Text Parsing Pipeline
- بناء قواعد التصحيح النحوي
- بناء القاموس الإملائي
- تصميم الشاشات الرئيسية للتطبيق
- إعداد البنية الأساسية للـ App (Project Structure)

### Sprint 2 – Release 1.5 (Multi-platform Release | 6 Weeks)

Sprint Goal:
توسيع استخدام XNoob على أكثر من منصة مع تحسين الدقة وتجربة المستخدم.

Sprint Scope
- توفير أدوات استخدام التطبيق على أكثر من منصة
- تحسين Accuracy في المنطق والمعلومات

Sprint Deliverables
- إصدار iOS
- Chrome / Edge Extension
- Floating Bubble (بدون تغيير الكيبورد)
- Writing Sync عبر الأجهزة (encrypted)
- تحسين Informational Correction
- تحسين Logical Correction

Sprint Activities (What Happens)
- تطوير نسخة iOS
- برمجة Browser Extension
- تطوير Floating Bubble باستخدام Accessibility API
- إضافة مزامنة النصوص بين الأجهزة
- تحسين نماذج كشف الأخطاء المنطقية
- تحسين دقة اكتشاف المعلومات غير الدقيقة
- جمع Feedback من Beta Testing
- تحسين تجربة المستخدم بناءً على النتائج

Sprint Outcome
> XNoob يعمل بسلاسة على عدة منصات مع دقة أعلى وتجربة استخدام أفضل.

### Sprint 3 – AI Integration + Core Correctors (Week 3–4)

Objective: دمج الذكاء الاصطناعي + أول نسخة من التصحيحات

Deliverables
- Rewriting Engine
- User Style Learning v1
- Logic Correction v1
- Information Correction v1
- Secure Local Storage

What Happens?
- توصيل التطبيق بواجهة AI backend
- تطوير خوارزمية تعلم أسلوب الكتابة من الكتابات السابقة
- بناء نموذج كشف التناقضات المنطقية
- بناء نموذج اكتشاف المعلومات غير الدقيقة
- ربط UI بنتائج التصحيح
- تجهيز شاشة "Rewrite Result"
