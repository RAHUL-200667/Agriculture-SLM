
import { useState } from 'react'
import {
  Sprout,
  Send,
  Leaf,
  Droplets,
  Bug,
  CloudSun,
  Languages,
  MessageCircle,
  ShieldCheck,
  LoaderCircle,
  Sparkles,
  Wheat,
  BookOpen,
  Bot,
  UserRound,
  AlertCircle,
  CheckCircle2,
  ArrowUpRight,
  Menu,
} from 'lucide-react'

const suggestions = [
  { text: 'गेहूं की सिंचाई कब करें?', icon: Droplets, tag: 'Irrigation' },
  { text: 'फसल में कीड़े लग गए हैं', icon: Bug, tag: 'Pest management' },
  { text: 'टमाटर के पत्ते पीले हो रहे हैं', icon: Leaf, tag: 'Crop health' },
  { text: 'धान में खाद कब डालें?', icon: Wheat, tag: 'Fertilizer' },
]

function App() {
  const [question, setQuestion] = useState('')
  const [reference, setReference] = useState('')
  const [language, setLanguage] = useState('Hindi')
  const [messages, setMessages] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  const handleSend = async (e) => {
    e.preventDefault()
    if (!question.trim() || loading) return

    const userQuestion = question.trim()
    const sourceReference = reference.trim()

    setError('')
    setLoading(true)
    setQuestion('')

    setMessages((prev) => [
      ...prev,
      { text: userQuestion, sender: 'user' },
    ])

    try {
      const result = await fetch('http://127.0.0.1:8000/api/ask', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          question: userQuestion,
          reference: sourceReference,
        }),
      })

      if (!result.ok) {
        throw new Error(`Server error: ${result.status}`)
      }

      const data = await result.json()

      if (data.error) throw new Error(data.error)

      setMessages((prev) => [
        ...prev,
        {
          sender: 'bot',
          text: data.response.answer,
          abstained: data.response.abstained,
          humanHelp: data.response.human_help,
          parsed: data.parsed,
        },
      ])
    } catch (err) {
      setError(
        'Backend से connection नहीं हो पाया। कृपया जाँचें कि FastAPI server चालू है या नहीं।'
      )
      console.error(err)
    } finally {
      setLoading(false)
    }
  }

  const handleSuggestion = (text) => {
    setQuestion(text)
    document.getElementById('farmer-question')?.focus()
  }

  return (
    <div className="min-h-screen bg-[#f4f7f1] text-slate-800">
      {/* Top navigation */}
      <header className="sticky top-0 z-20 border-b border-emerald-100/80 bg-white/90 backdrop-blur-xl">
        <div className="mx-auto flex max-w-[1440px] items-center justify-between px-5 py-4 lg:px-8">
          <div className="flex items-center gap-3">
            <div className="flex h-11 w-11 items-center justify-center rounded-2xl bg-emerald-700 text-white shadow-lg shadow-emerald-900/15">
              <Sprout size={25} />
            </div>
            <div>
              <h1 className="text-lg font-extrabold tracking-tight text-emerald-950">
                Agriculture<span className="text-emerald-600">-SLM</span>
              </h1>
              <p className="text-[11px] font-medium tracking-wide text-slate-500">
                SMART FARMER ASSISTANT
              </p>
            </div>
          </div>

          <div className="hidden items-center gap-2 rounded-full border border-emerald-100 bg-emerald-50 px-4 py-2 text-xs font-semibold text-emerald-800 sm:flex">
            <span className="h-2 w-2 rounded-full bg-emerald-500" />
            Research Prototype
          </div>

          <div className="flex items-center gap-2 text-sm text-slate-500 sm:hidden">
            <Menu size={20} />
          </div>
        </div>
      </header>

      <main className="mx-auto max-w-[1440px] px-4 py-7 sm:px-6 lg:px-8 lg:py-10">
        {/* Hero section */}
        <section className="relative mb-8 overflow-hidden rounded-[28px] bg-gradient-to-br from-[#103f2d] via-[#12613f] to-[#18804e] px-6 py-9 text-white shadow-xl shadow-emerald-950/10 sm:px-9 lg:px-12 lg:py-12">
          <div className="pointer-events-none absolute -right-12 -top-24 h-72 w-72 rounded-full border-[35px] border-white/5" />
          <div className="pointer-events-none absolute -bottom-32 right-1/4 h-72 w-72 rounded-full bg-lime-300/10 blur-3xl" />

          <div className="relative grid items-center gap-8 lg:grid-cols-[1fr_300px]">
            <div>
              <div className="mb-5 inline-flex items-center gap-2 rounded-full border border-white/15 bg-white/10 px-3.5 py-2 text-xs font-semibold text-emerald-50">
                <Sparkles size={14} />
                Technology for smarter farming
              </div>

              <h2 className="max-w-2xl text-3xl font-extrabold leading-tight tracking-tight sm:text-4xl lg:text-[46px]">
                हर किसान के सवाल का
                <span className="block text-lime-300">समझदारी से जवाब।</span>
              </h2>

              <p className="mt-5 max-w-xl text-sm leading-7 text-emerald-50/85 sm:text-base">
                फसल, सिंचाई, खाद और कीट प्रबंधन से जुड़े सवाल
                हिंदी, Roman Hindi या English में पूछें।
                जवाब उपलब्ध reference information पर आधारित होता है।
              </p>

              <div className="mt-7 flex flex-wrap gap-3 text-xs font-medium">
                <span className="flex items-center gap-2 rounded-full bg-white/10 px-3.5 py-2">
                  <Languages size={15} /> Multilingual queries
                </span>
                <span className="flex items-center gap-2 rounded-full bg-white/10 px-3.5 py-2">
                  <ShieldCheck size={15} /> Reference-based answers
                </span>
              </div>
            </div>

            <div className="hidden justify-center lg:flex">
              <div className="relative flex h-52 w-52 items-center justify-center rounded-full border border-white/15 bg-white/[0.07]">
                <div className="absolute inset-4 rounded-full border border-dashed border-white/20" />
                <div className="flex h-32 w-32 items-center justify-center rounded-[34px] bg-lime-300 text-emerald-950 shadow-2xl shadow-black/20">
                  <Sprout size={76} strokeWidth={1.4} />
                </div>
                <div className="absolute -right-2 top-8 rounded-2xl bg-white p-3 text-emerald-700 shadow-lg">
                  <Wheat size={23} />
                </div>
                <div className="absolute -bottom-1 left-0 rounded-2xl bg-white p-3 text-emerald-700 shadow-lg">
                  <Leaf size={23} />
                </div>
              </div>
            </div>
          </div>
        </section>

        {/* Feature cards */}
        <section className="mb-8 grid grid-cols-1 gap-4 sm:grid-cols-3">
          <div className="flex items-center gap-4 rounded-2xl border border-emerald-100 bg-white p-4 shadow-sm">
            <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-emerald-50 text-emerald-700">
              <Languages size={22} />
            </div>
            <div>
              <p className="text-sm font-bold text-slate-800">Multilingual</p>
              <p className="mt-1 text-xs text-slate-500">Hindi · Roman Hindi · English</p>
            </div>
          </div>

          <div className="flex items-center gap-4 rounded-2xl border border-emerald-100 bg-white p-4 shadow-sm">
            <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-sky-50 text-sky-700">
              <BookOpen size={22} />
            </div>
            <div>
              <p className="text-sm font-bold text-slate-800">Source-grounded</p>
              <p className="mt-1 text-xs text-slate-500">Uses supplied reference text</p>
            </div>
          </div>

          <div className="flex items-center gap-4 rounded-2xl border border-emerald-100 bg-white p-4 shadow-sm">
            <div className="flex h-11 w-11 items-center justify-center rounded-xl bg-amber-50 text-amber-700">
              <ShieldCheck size={22} />
            </div>
            <div>
              <p className="text-sm font-bold text-slate-800">Safety-aware</p>
              <p className="mt-1 text-xs text-slate-500">Can abstain when evidence is insufficient</p>
            </div>
          </div>
        </section>

        {/* Main workspace */}
        <section className="grid items-start gap-6 lg:grid-cols-[minmax(0,1fr)_330px]">
          {/* Chat panel */}
          <div className="overflow-hidden rounded-[26px] border border-emerald-100 bg-white shadow-sm">
            <div className="flex flex-wrap items-center justify-between gap-3 border-b border-slate-100 px-5 py-5 sm:px-7">
              <div className="flex items-center gap-3">
                <div className="flex h-11 w-11 items-center justify-center rounded-2xl bg-emerald-100 text-emerald-800">
                  <MessageCircle size={22} />
                </div>
                <div>
                  <h3 className="font-bold text-slate-900">Farmer Assistant</h3>
                  <p className="mt-0.5 text-xs text-slate-500">Ask your agriculture question</p>
                </div>
              </div>

              <label className="flex items-center gap-2 rounded-xl border border-slate-200 bg-slate-50 px-3 py-2 text-xs text-slate-600">
                <Languages size={16} className="text-emerald-700" />
                <select
                  value={language}
                  onChange={(e) => setLanguage(e.target.value)}
                  className="cursor-pointer bg-transparent font-semibold outline-none"
                  aria-label="Preferred language"
                >
                  <option>Hindi</option>
                  <option>Roman Hindi</option>
                  <option>English</option>
                </select>
              </label>
            </div>

            <div className="min-h-[310px] space-y-5 bg-[#fbfdf9] px-4 py-6 sm:px-7">
              <div className="flex items-start gap-3">
                <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-emerald-700 text-white">
                  <Bot size={19} />
                </div>
                <div className="max-w-[88%] rounded-2xl rounded-tl-md border border-emerald-100 bg-white px-4 py-3.5 shadow-sm">
                  <p className="text-sm font-bold text-emerald-950">
                    नमस्ते किसान भाई! 👋
                  </p>
                  <p className="mt-1.5 text-sm leading-6 text-slate-600">
                    मैं आपका कृषि सहायक हूँ। अपनी फसल से जुड़ा सवाल पूछिए।
                    बेहतर जवाब के लिए trusted reference information भी दें।
                  </p>
                </div>
              </div>

              {messages.map((message, index) => (
                <div
                  key={index}
                  className={`flex items-start gap-3 ${
                    message.sender === 'user' ? 'justify-end' : 'justify-start'
                  }`}
                >
                  {message.sender === 'bot' && (
                    <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-emerald-700 text-white">
                      <Bot size={19} />
                    </div>
                  )}

                  <div
                    className={`max-w-[88%] rounded-2xl px-4 py-3.5 text-sm leading-6 shadow-sm ${
                      message.sender === 'user'
                        ? 'rounded-tr-md bg-emerald-700 text-white'
                        : 'rounded-tl-md border border-slate-100 bg-white text-slate-700'
                    }`}
                  >
                    <p className="whitespace-pre-wrap">{message.text}</p>

                    {message.sender === 'bot' && (
                      <>
                        {message.parsed && (
                          <div className="mt-4 rounded-xl border border-slate-100 bg-slate-50 p-3">
                            <p className="mb-2 text-[10px] font-bold uppercase tracking-wider text-slate-500">
                              Query analysis
                            </p>
                            <div className="grid grid-cols-1 gap-2 text-xs sm:grid-cols-3">
                              <div>
                                <p className="text-slate-400">Crop</p>
                                <p className="font-semibold text-slate-700">{message.parsed.crop}</p>
                              </div>
                              <div>
                                <p className="text-slate-400">Category</p>
                                <p className="font-semibold text-slate-700">{message.parsed.query_category}</p>
                              </div>
                              <div>
                                <p className="text-slate-400">Entity</p>
                                <p className="font-semibold text-slate-700">{message.parsed.specific_entity}</p>
                              </div>
                            </div>
                          </div>
                        )}

                        <div className={`mt-3 flex items-center gap-2 text-xs font-semibold ${
                          message.abstained ? 'text-amber-700' : 'text-emerald-700'
                        }`}>
                          {message.abstained
                            ? <AlertCircle size={15} />
                            : <CheckCircle2 size={15} />}
                          {message.abstained
                            ? 'Insufficient reference information'
                            : 'Response generated from supplied reference'}
                        </div>

                        {message.humanHelp && (
                          <p className="mt-2 border-t border-slate-100 pt-2 text-xs leading-5 text-slate-500">
                            {message.humanHelp}
                          </p>
                        )}
                      </>
                    )}
                  </div>

                  {message.sender === 'user' && (
                    <div className="flex h-9 w-9 shrink-0 items-center justify-center rounded-xl bg-slate-200 text-slate-600">
                      <UserRound size={18} />
                    </div>
                  )}
                </div>
              ))}

              {loading && (
                <div className="flex items-center gap-3">
                  <div className="flex h-9 w-9 items-center justify-center rounded-xl bg-emerald-700 text-white">
                    <Bot size={19} />
                  </div>
                  <div className="flex items-center gap-2 rounded-2xl border border-emerald-100 bg-white px-4 py-3 text-sm text-emerald-800">
                    <LoaderCircle size={17} className="animate-spin" />
                    जवाब तैयार हो रहा है...
                  </div>
                </div>
              )}
            </div>

            <div className="border-t border-slate-100 px-4 py-5 sm:px-7">
              {error && (
                <div className="mb-4 flex items-start gap-2 rounded-xl border border-red-100 bg-red-50 p-3 text-sm text-red-700">
                  <AlertCircle size={18} className="mt-0.5 shrink-0" />
                  {error}
                </div>
              )}

              <form onSubmit={handleSend}>
                <label htmlFor="farmer-question" className="mb-2 block text-sm font-bold text-slate-800">
                  Your question
                </label>
                <textarea
                  id="farmer-question"
                  value={question}
                  onChange={(e) => setQuestion(e.target.value)}
                  placeholder="उदाहरण: गेहूं की सिंचाई कब करनी चाहिए?"
                  rows={3}
                  className="w-full resize-none rounded-2xl border border-slate-200 bg-slate-50 p-4 text-sm leading-6 outline-none transition placeholder:text-slate-400 focus:border-emerald-500 focus:bg-white focus:ring-4 focus:ring-emerald-500/10"
                />

                <label htmlFor="trusted-reference" className="mb-2 mt-5 flex items-center gap-2 text-sm font-bold text-slate-800">
                  <BookOpen size={16} className="text-emerald-700" />
                  Trusted reference information
                  <span className="rounded-md bg-amber-50 px-2 py-0.5 text-[10px] font-semibold text-amber-700">
                    DEMO INPUT
                  </span>
                </label>
                <textarea
                  id="trusted-reference"
                  value={reference}
                  onChange={(e) => setReference(e.target.value)}
                  placeholder="यहाँ विश्वसनीय कृषि स्रोत से मिली जानकारी डालें..."
                  rows={3}
                  className="w-full resize-none rounded-2xl border border-slate-200 bg-slate-50 p-4 text-sm leading-6 outline-none transition placeholder:text-slate-400 focus:border-emerald-500 focus:bg-white focus:ring-4 focus:ring-emerald-500/10"
                />

                <div className="mt-4 flex flex-col-reverse items-start justify-between gap-3 sm:flex-row sm:items-center">
                  <p className="text-xs leading-5 text-slate-400">
                    Preferred language: <span className="font-semibold text-slate-600">{language}</span>
                    <br />
                    Answer language depends on the supplied reference.
                  </p>

                  <button
                    type="submit"
                    disabled={loading || !question.trim()}
                    className="inline-flex w-full items-center justify-center gap-2 rounded-xl bg-emerald-700 px-6 py-3 text-sm font-bold text-white shadow-lg shadow-emerald-900/15 transition hover:-translate-y-0.5 hover:bg-emerald-800 hover:shadow-xl disabled:cursor-not-allowed disabled:bg-slate-300 disabled:shadow-none sm:w-auto"
                  >
                    {loading ? 'Processing...' : 'Send question'}
                    {loading
                      ? <LoaderCircle size={17} className="animate-spin" />
                      : <Send size={16} />}
                  </button>
                </div>
              </form>
            </div>
          </div>

          {/* Right information panel */}
          <aside className="space-y-5">
            <div className="rounded-[24px] border border-emerald-100 bg-white p-5 shadow-sm">
              <div className="mb-4 flex items-center justify-between">
                <h3 className="font-bold text-slate-900">Explore topics</h3>
                <Sparkles size={18} className="text-emerald-600" />
              </div>
              <p className="mb-4 text-xs leading-5 text-slate-500">
                Try one of these sample farmer queries.
              </p>

              <div className="space-y-2.5">
                {suggestions.map((item, index) => {
                  const Icon = item.icon
                  return (
                    <button
                      key={index}
                      type="button"
                      onClick={() => handleSuggestion(item.text)}
                      className="group flex w-full items-center gap-3 rounded-2xl border border-slate-100 p-3 text-left transition hover:border-emerald-200 hover:bg-emerald-50"
                    >
                      <div className="flex h-10 w-10 shrink-0 items-center justify-center rounded-xl bg-emerald-50 text-emerald-700 transition group-hover:bg-emerald-100">
                        <Icon size={19} />
                      </div>
                      <div className="min-w-0 flex-1">
                        <p className="text-[10px] font-semibold uppercase tracking-wide text-emerald-700">
                          {item.tag}
                        </p>
                        <p className="mt-1 text-xs font-semibold leading-5 text-slate-700">
                          {item.text}
                        </p>
                      </div>
                      <ArrowUpRight size={15} className="shrink-0 text-slate-300 transition group-hover:text-emerald-700" />
                    </button>
                  )
                })}
              </div>
            </div>

            <div className="rounded-[24px] border border-sky-100 bg-gradient-to-br from-sky-50 to-white p-5">
              <div className="mb-3 flex h-10 w-10 items-center justify-center rounded-xl bg-sky-100 text-sky-700">
                <ShieldCheck size={21} />
              </div>
              <h3 className="font-bold text-slate-900">Responsible assistance</h3>
              <p className="mt-2 text-xs leading-6 text-slate-600">
                The prototype uses supplied reference information. If the source
                is missing or not relevant, it can abstain instead of making an
                unsupported claim.
              </p>
            </div>

            <div className="rounded-[24px] border border-amber-100 bg-amber-50/80 p-5">
              <div className="mb-3 flex items-center gap-2 text-amber-800">
                <AlertCircle size={19} />
                <h3 className="text-sm font-bold">Important note</h3>
              </div>
              <p className="text-xs leading-6 text-amber-900/80">
                This is an academic prototype, not a substitute for expert
                agricultural advice. For crop-specific decisions, consult your
                nearest KVK or Kisan Call Centre.
              </p>
            </div>
          </aside>
        </section>

        {/* Footer */}
        <footer className="mt-9 flex flex-col items-center justify-between gap-3 border-t border-emerald-100 py-6 text-center sm:flex-row sm:text-left">
          <div className="flex items-center gap-2 text-sm font-bold text-emerald-900">
            <Sprout size={18} />
            Agriculture-SLM
          </div>
          <p className="text-xs text-slate-400">
            AI for Farmers · Academic Project Prototype
          </p>
        </footer>
      </main>
    </div>
  )
}

export default App
