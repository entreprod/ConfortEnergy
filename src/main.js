import Vue from 'vue'
import App from './App.vue'
import vuetify from './plugins/vuetify'
import router from './router'

// Polices auto-hébergées (aucune dépendance CDN)
import '@fontsource/inter/400.css'
import '@fontsource/inter/500.css'
import '@fontsource/inter/600.css'
import '@fontsource/inter/700.css'
import '@fontsource/fraunces/400.css'
import '@fontsource/fraunces/500.css'
import '@fontsource/fraunces/600.css'
import '@fontsource/fraunces/700.css'
import '@fontsource/fraunces/900.css'
import '@mdi/font/css/materialdesignicons.css'

import './styles/global.css'

Vue.config.productionTip = false

// Animation d'apparition au scroll
Vue.directive('reveal', {
  inserted(el) {
    el.classList.add('reveal');
    const io = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          el.classList.add('is-visible');
          io.unobserve(el);
        }
      });
    }, { threshold: 0.12 });
    io.observe(el);
  },
})

new Vue({
  vuetify,
  router,
  render: h => h(App)
}).$mount('#app')
