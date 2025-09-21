import globals from 'globals';
import pluginJs from '@eslint/js';
import tseslint from 'typescript-eslint';
import pluginVue from 'eslint-plugin-vue';
import eslintConfigPrettier from 'eslint-config-prettier';

export default [
  // Base configurations for JavaScript and Vue
  pluginJs.configs.recommended,
  ...tseslint.configs.recommended,
  ...pluginVue.configs['flat/recommended'],

  // Prettier config to disable ESLint rules that conflict with Prettier
  eslintConfigPrettier,

  {
    // Apply configurations to all files
    languageOptions: {
      globals: {
        ...globals.browser, // Standard browser global variables (like `document`, `window`)
        ...globals.node, // Standard Node.js global variables
      },
      parserOptions: {
        ecmaVersion: 'latest', // Use the latest ECMAScript features
        sourceType: 'module', // Use ES modules
      },
    },
    // Define custom rules
    rules: {
      'vue/multi-word-component-names': 'off', // Allows single-word component names like `Tasks.vue`
      'vue/no-reserved-component-names': 'error',
      'no-unused-vars': 'warn', // Warn about unused variables instead of causing an error
      'no-console': 'warn', // Warn about `console.log` statements
    },
  },
];
