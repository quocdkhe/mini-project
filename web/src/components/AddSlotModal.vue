<script setup lang="ts">
import { ref, defineProps } from "vue";
import { useRouter } from "vue-router";
import { useToast } from "vue-toastification";
import api from "@/utils/api";
import { handleException } from "@/utils/exception";
const toast = useToast();
const router = useRouter();

const props = defineProps<{
  date: Date;
}>();

const isOpen = ref(false);
const timeStart = ref("");
const timeEnd = ref("");
const price = ref("");

const emit = defineEmits(["slot-added"]);

async function submitSlot() {
  try {
    await api.post("/schedules", {
      date: props.date,
      slots: [
        {
          time_start: timeStart.value,
          time_end: timeEnd.value,
          price: price.value,
        },
      ],
    });
    emit("slot-added", props.date);
    isOpen.value = false;
  } catch (error: any) {
    handleException(toast, error, router);
  }
}
</script>

<template lang="pug">
v-dialog(v-model="isOpen" persistent max-width="400")
  template(#activator="{ props }")
    v-btn(v-bind="props" color="primary" text="Thêm slot")

  v-card(v-if="isOpen")
    v-card-title.text-h6.font-weight-bold Thêm slot
    v-card-text
      v-row(dense)
        v-col(cols="12")
          v-text-field(
            v-model="timeStart"
            label="Giờ bắt đầu"
            type="time"
            prepend-inner-icon="mdi-clock-time-four-outline"
            density="comfortable"
            variant="outlined"
          )
        v-col(cols="12")
          v-text-field(
            v-model="timeEnd"
            label="Giờ kết thúc"
            type="time"
            prepend-inner-icon="mdi-clock-time-four-outline"
            density="comfortable"
            variant="outlined"
          )
        v-col(cols="12")
          v-text-field(
            v-model="price"
            label="Giá thành (VNĐ)"
            type="number"
            density="comfortable"
            variant="outlined"
          )

    v-card-actions
      v-spacer
      v-btn(color="primary" @click="submitSlot") THÊM
      v-btn(color="primary" @click="isOpen = false") Đóng
</template>
