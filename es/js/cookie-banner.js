/*----------------------------------------------
12. Cookie Notice
----------------------------------------------*/

jQuery(function ($) {

    'use strict';

    let cookieNotice = true;

    if (cookieNotice) {

        // Translate
        gdprCookieNoticeLocales.en = {
            description: 'We use cookies to provide you with a better browsing experience, personalize content and ads, offer social media features, and analyze our traffic. Learn about how we use cookies and how you can control them by clicking on settings. You agree to our cookies if you continue using this website.',
            settings: 'Settings',
            accept: 'Accept',
            statement: 'Information',
            save: 'Save Settings',
            always_on: 'Always Active',
            cookie_essential_title: 'Essential Cookies',
            cookie_essential_desc: 'Necessary cookies help make a website usable by enabling basic functions such as navigation and access to secure areas. The website cannot function properly without these cookies.',
            cookie_performance_title: 'Performance Cookies',
            cookie_performance_desc: 'These cookies are used to improve the performance and functionality of our websites, but are not essential for their use. For example, they store your preferred language or the region you are in.',
            cookie_analytics_title: 'Analytics Cookies',
            cookie_analytics_desc: 'We use analytics cookies to help us measure how users interact with website content, which helps us personalize our websites and applications for you in order to enhance your experience.',
            cookie_marketing_title: 'Marketing Cookies',
            cookie_marketing_desc: 'These cookies are used to make advertising messages more relevant to you and your interests. The goal is to display ads that are relevant and engaging for the individual user, and therefore more valuable for publishers and third-party advertisers.'
        }

        gdprCookieNotice({
            locale: 'en', // This is the default value
            timeout: 2000, // Time until the cookie bar appears
            expiration: 30, // This is the default value, in days
            domain: window.location.hostname, // If you run the same cookie notice on all subdomains, define the main domain starting with a .
            implicit: true, // Accept cookies on page scroll automatically
            statement: '/cookies', // Link to your cookie statement page
            performance: ['JSESSIONID'], // Cookies in the performance category.
            analytics: ['ga'], // Cookies in the analytics category.
            marketing: ['SSID'] // Cookies in the marketing category.
        })
    }
})