import { quote } from './quote.js';

export function handleRequest(request, response) {
  const url = URL.parse(request.url, 'http://localhost');
  if (request.method !== 'GET' || url?.pathname !== '/api/quote') {
    send(response, 404, { error: 'Route unavailable.' });
    return;
  }
  const raw = url.searchParams.get('seats') ?? '';
  if (!/^[1-9][0-9]{0,2}$/.test(raw) || Number(raw) > 100) {
    send(response, 422, { error: 'Enter a whole number from 1 to 100.' });
    return;
  }
  send(response, 200, quote(Number(raw)));
}

function send(response, status, data) {
  response.writeHead(status, { 'Content-Type': 'application/json; charset=utf-8' });
  response.end(JSON.stringify(data));
}
