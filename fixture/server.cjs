const http = require('node:http');
const { readFileSync } = require('node:fs');
const { join } = require('node:path');

const storefront = readFileSync(join(__dirname, 'index.html'));
const notebook = { id: 'notebook', name: 'Field notebook', inStock: 3 };

function sendJson(response, status, body) {
  response.writeHead(status, { 'content-type': 'application/json' });
  response.end(JSON.stringify(body));
}

http.createServer((request, response) => {
  if (request.method !== 'GET') {
    sendJson(response, 405, { code: 'method_not_allowed' });
    return;
  }

  switch (request.url) {
    case '/':
      response.writeHead(200, { 'content-type': 'text/html; charset=utf-8' });
      response.end(storefront);
      break;
    case '/health':
      sendJson(response, 200, { status: 'ready' });
      break;
    case '/api/items/notebook':
      sendJson(response, 200, notebook);
      break;
    default:
      sendJson(response, 404, { code: 'item_not_found' });
  }
}).listen(8080, '0.0.0.0');
