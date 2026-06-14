import Vue from 'vue'
import VueRouter from 'vue-router'
import Home from '../views/Home.vue'

Vue.use(VueRouter)

const DESC = "Confort Energy — rénovation et décoration d'intérieur, isolation et rénovation énergétique. Découvrez nos réalisations avant/après. Devis gratuit.";

const routes = [
  {
    path: '/',
    name: 'accueil',
    component: Home,
    meta: {
      title: 'Confort Energy — Rénovation & Décoration d\'intérieur',
      description: DESC,
    },
  },
  {
    path: '/realisations',
    name: 'realisations',
    component: () => import('../views/Realisations.vue'),
    meta: {
      title: 'Nos réalisations avant/après — Confort Energy',
      description: 'Salon, cuisine, salle de bain : découvrez nos rénovations d\'intérieur en images, avant et après transformation.',
    },
  },
  {
    path: '/services',
    name: 'services',
    component: () => import('../views/Services.vue'),
    meta: {
      title: 'Nos services de rénovation — Confort Energy',
      description: 'Rénovation intérieure, décoration, isolation thermique, rénovation énergétique : un accompagnement complet de A à Z.',
    },
  },
  {
    path: '/contact',
    name: 'contact',
    component: () => import('../views/Contact.vue'),
    meta: {
      title: 'Contact & devis gratuit — Confort Energy',
      description: 'Demandez votre devis gratuit. Confort Energy intervient pour vos projets de rénovation et de décoration intérieure.',
    },
  },
  { path: '*', redirect: '/' },
]

const router = new VueRouter({
  mode: 'history',
  routes,
  scrollBehavior(to) {
    if (to.hash) return { selector: to.hash, behavior: 'smooth' };
    return { x: 0, y: 0 };
  },
})

function setMeta(name, content) {
  let el = document.querySelector(`meta[name="${name}"]`);
  if (!el) {
    el = document.createElement('meta');
    el.setAttribute('name', name);
    document.head.appendChild(el);
  }
  el.setAttribute('content', content);
}

router.afterEach((to) => {
  if (to.meta && to.meta.title) document.title = to.meta.title;
  if (to.meta && to.meta.description) setMeta('description', to.meta.description);
})

export default router
