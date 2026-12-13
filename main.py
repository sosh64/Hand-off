
export default {
  async fetch(request) {
    const RELAY_SECRET = "YRrn7Pj!$V&1k$304&M*0ng2E&@zbC9KH5^xrM*50AZ6ufjGTYe5afRVSbr9QS8C";
    if (request.headers.get("x-relay-secret") !== RELAY_SECRET) {
      return new Response("forbidden", { status: 403 });
    }

    // /token -> oauth2/token ; anything else maps to /api/v10/<path>
    let url;
    if (new URL(request.url).pathname.startsWith("/token")) {
      url = "https://discord.com/api/v10/oauth2/token";
    } else {
      const path = new URL(request.url).pathname.replace(/^\/api\/v10\/?/, "");
      url = `https://discord.com/api/v10/${path}`;
      if (new URL(request.url).search) url += new URL(request.url).search;
    }

    const headers = new Headers(request.headers);
    headers.delete("x-relay-secret");
    headers.set("User-Agent", "DiscordBot (https://py-jzpq.onrender.com, 1.0)");
    headers.set("Accept", "application/json");
    headers.delete("host");

    const res = await fetch(url, {
      method: request.method,
      headers,
      body: ["GET", "HEAD"].includes(request.method) ? undefined : await request.text(),
    });

    return new Response(res.body, {
      status: res.status,
      headers: { "Content-Type": res.headers.get("Content-Type") || "application/json" },
    });
  },
};