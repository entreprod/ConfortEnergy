import Vue from 'vue';
import Vuetify from 'vuetify/lib/framework';

Vue.use(Vuetify);

export default new Vuetify({
    icons: { iconfont: 'mdi' },
    theme: {
        dark: false,
        options: { customProperties: true },
        themes: {
            light: {
                primary: '#204f55',   // pétrole de marque (la maison)
                secondary: '#0d1b32', // marine de marque (le texte)
                accent: '#204f55',
            },
        },
    },
});
