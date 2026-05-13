/**
 * EnlightCloud Widget Loader
 * Zero-dependency vanilla JS loader.
 * Reads config from its own <script> tag attributes, injects the mount div,
 * and dynamically imports the ESM widget bundle.
 */
(function () {
  'use strict';

  // Find this script tag (works async too — last script in DOM at eval time,
  // or we search by src pattern).
  var scripts = document.querySelectorAll('script[data-api-url]');
  var currentScript = scripts[scripts.length - 1];

  var apiUrl = (currentScript && currentScript.getAttribute('data-api-url')) || 'http://localhost:8001';
  var primaryColor = (currentScript && currentScript.getAttribute('data-primary-color')) || '#0066CC';
  var widgetTitle = (currentScript && currentScript.getAttribute('data-widget-title')) || 'Ask EnlightCloud';

  // Inject mount point
  var root = document.getElementById('enlightcloud-widget-root');
  if (!root) {
    root = document.createElement('div');
    root.id = 'enlightcloud-widget-root';
    document.body.appendChild(root);
  }

  // Store config on the root element for the React app to read
  root.setAttribute('data-api-url', apiUrl);
  root.setAttribute('data-primary-color', primaryColor);
  root.setAttribute('data-widget-title', widgetTitle);

  // Derive bundle URL relative to this script
  var scriptSrc = currentScript ? currentScript.src : '';
  var bundleUrl = scriptSrc
    ? scriptSrc.replace('widget-loader.js', 'enlightcloud-widget.js')
    : '/enlightcloud-widget.js';

  // Dynamically import the ESM bundle
  var tag = document.createElement('script');
  tag.type = 'module';
  tag.src = bundleUrl;
  document.head.appendChild(tag);
})();
