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
                primary: '#204F55',    // pétrole de marque
                secondary: '#2B2724',  // charbon chaleureux
                accent: '#C2724E',     // terracotta
                sand: '#EFE7DC',       // sable / lin clair
                lin: '#FAF6F0',        // fond chaleureux
                success: '#6E8B6A',
            },
        },
    },
});
