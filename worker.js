// Redirects the old *.workers.dev address to the custom domain (301, path and query kept).
// Requests on the custom domain are served from the static assets as usual.
const NEW_HOST = 'gacha.japantravellabs.com';

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (url.hostname.endsWith('.workers.dev')) {
      url.protocol = 'https:';
      url.hostname = NEW_HOST;
      url.port = '';
      return Response.redirect(url.toString(), 301);
    }
    return env.ASSETS.fetch(request);
  },
};
