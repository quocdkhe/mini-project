<!-- ConfirmDialog.vue -->
<template lang="pug">
v-dialog(v-model="internalShow" max-width="400" persistent)
  v-card
    v-card-title.text-h6 {{ title }}
    v-card-text {{ message }}
    v-card-actions
      v-spacer
      v-btn(text @click="cancel") Hủy
      v-btn(color="red" text @click="confirm") Xác nhận
</template>

<script setup lang="ts">
import { ref, watch } from "vue";

const props = defineProps<{
  modelValue: boolean;
  title: string;
  message: string;
}>();
const emit = defineEmits(["update:modelValue", "confirm", "cancel"]);

const internalShow = ref(props.modelValue);
watch(
  () => props.modelValue,
  (val) => (internalShow.value = val)
);
watch(internalShow, (val) => emit("update:modelValue", val));

const confirm = () => {
  emit("confirm");
  internalShow.value = false;
};

const cancel = () => {
  emit("cancel");
  internalShow.value = false;
};
</script>
