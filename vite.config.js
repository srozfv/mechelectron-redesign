import { defineConfig } from 'vite';
import { resolve } from 'node:path';

const pages = {
  home: 'index.html',
  catalog: 'catalog/index.html',
  product: 'product/index.html',
  support: 'support/index.html',
  partners: 'partners/index.html',
  news: 'news/index.html',
  about: 'about/index.html',
  contacts: 'contacts/index.html',
};

export default defineConfig({
  base: './',
  build: {
    rollupOptions: {
      input: Object.fromEntries(Object.entries(pages).map(([name, file]) => [name, resolve(file)])),
    },
  },
});
