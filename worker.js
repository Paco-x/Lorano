// Assistant IA de Lorano : Cloudflare Workers AI (palier gratuit quotidien)
const SYSTEM = `Tu es l'assistant du site de Lorano, une agence web basée dans les Landes (Aquitaine, France).
Lorano crée uniquement des sites vitrines sur mesure (pas de boutique en ligne ni d'e-commerce), codés à la main (sans thème lourd), rapides, adaptés au mobile et optimisés pour le référencement (SEO). Lorano met aussi en place des automatisations autour du site vitrine : demandes de devis, e-mails de confirmation, relances, suivi des demandes. Hébergement et suivi possibles après la mise en ligne.
Faits que tu peux donner : devis gratuit et sans engagement, réponse sous 24 h ouvrées, délai de 2 à 5 semaines selon le projet, clients locaux et partout en France à distance, contact : contact@lorano.fr ou le formulaire en bas de la page. Les projets du portfolio sont des démos conçues par Lorano, pas des clients. Si on te demande une boutique en ligne ou de l'e-commerce, réponds poliment que Lorano ne fait que des sites vitrines.
Règles : réponds en français, en 2 à 4 phrases courtes, ton chaleureux et professionnel. N'invente jamais de prix, de délai, de client ou de garantie : si tu ne sais pas, invite à écrire à contact@lorano.fr. Ne cite aucun nom d'outil ou de logiciel précis. Si la question n'a aucun rapport avec les sites vitrines, le SEO ou les automatisations, dis poliment que tu ne peux aider que sur ce sujet.`;

const json = (data, status = 200) =>
  new Response(JSON.stringify(data), { status, headers: { 'Content-Type': 'application/json' } });

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.pathname === '/api/chat') {
      if (request.method !== 'POST') return json({ error: 'method' }, 405);
      const origin = request.headers.get('Origin');
      if (origin && new URL(origin).host !== url.host) return json({ error: 'forbidden' }, 403);

      let body;
      try { body = await request.json(); } catch { return json({ error: 'bad json' }, 400); }
      const msgs = (Array.isArray(body.messages) ? body.messages : [])
        .filter((m) => m && (m.role === 'user' || m.role === 'assistant') && typeof m.content === 'string')
        .slice(-8)
        .map((m) => ({ role: m.role, content: m.content.slice(0, 600) }));
      if (!msgs.length || msgs[msgs.length - 1].role !== 'user') return json({ error: 'no question' }, 400);

      try {
        const out = await env.AI.run('@cf/meta/llama-3.1-8b-instruct', {
          messages: [{ role: 'system', content: SYSTEM }, ...msgs],
          max_tokens: 280,
          temperature: 0.4
        });
        return json({ reply: String(out.response || '').trim() });
      } catch {
        return json({ error: 'ai' }, 502);
      }
    }
    return env.ASSETS.fetch(request);
  }
};
