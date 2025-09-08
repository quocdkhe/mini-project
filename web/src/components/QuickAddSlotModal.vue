<script setup lang="ts">
import { ref, defineProps } from "vue";
import { useRouter } from "vue-router";
import { useToast } from "vue-toastification";
import api from "@/utils/api";
import { handleException } from "@/utils/exception";
import { formatDateToYMD } from "@/utils/helper";
const toast = useToast();
const router = useRouter();

const props = defineProps<{
  date: Date;
}>();

const isOpen = ref(false);
const startTime = ref("07:30");
const slotCount = ref(3);
const duration = ref(30);
const price = ref("450000");
const isLoading = ref<boolean>(false);
const emit = defineEmits(["slots-added"]);

function buildPayload() {
  const slots = [];
  let [hour, minute] = startTime.value.split(":").map(Number);

  // Build json
  for (let i = 0; i < slotCount.value; i++) {
    // Format start time as HH:MM
    const time_start = `${String(hour).padStart(2, "0")}:${String(
      minute
    ).padStart(2, "0")}`;

    // Calculate end time by adding the duration to the current time
    let totalMinutes = hour * 60 + minute + duration.value;
    const endHour = Math.floor(totalMinutes / 60);
    const endMinute = totalMinutes % 60;

    // Format end time as HH:MM
    const time_end = `${String(endHour).padStart(2, "0")}:${String(
      endMinute
    ).padStart(2, "0")}`;

    slots.push({
      time_start,
      time_end,
      price: Number(price.value.replace(/\D/g, "")),
    });

    // Update hour and minute for the next slot iteration
    hour = endHour;
    minute = endMinute;
  }
  return slots;
}

async function handleSubmit() {
  const slots = buildPayload();
  // done build json
  const payload = {
    date: formatDateToYMD(props.date),
    slots,
  };

  // now, call the api to add slots

  try {
    isLoading.value = true;
    await api.post("/schedules", payload);
    emit("slots-added", props.date);
    toast.success("Thêm mới thành công");
  } catch (error: any) {
    handleException(toast, error, router);
  } finally {
    isLoading.value = false;
  }

  isOpen.value = false;
}
</script>

<template lang="pug">
v-dialog(v-model="isOpen" persistent max-width="500px")
  template(#activator="{ props }")
    v-btn(v-bind="props" color="primary") Thêm nhanh slot

  v-card(v-if="isOpen")
    v-card-title.text-h6.font-weight-bold Thêm nhanh slot

    v-card-text
      v-row(dense)
        v-col(cols="12")
          v-text-field(
            label="Giờ bắt đầu"
            v-model="startTime"
            type="time"
            prepend-inner-icon="mdi-clock-outline"
            density="comfortable"
            variant="outlined"
          )
        v-col(cols="12")
          v-text-field(
            label="Số lượng slot"
            v-model.number="slotCount"
            type="number"
            min="1"
            density="comfortable"
            variant="outlined"
          )
        v-col(cols="12")
          v-text-field(
            label="Thời lượng (phút)"
            v-model.number="duration"
            type="number"
            min="1"
            density="comfortable"
            variant="outlined"
          )
        v-col(cols="12")
          v-text-field(
            label="Giá thành (VNĐ)"
            v-model="price"
            density="comfortable"
            variant="outlined"
          )

    v-card-actions.justify-end
      v-progress-circular(
        v-if="isLoading"
        color="primary"
        indeterminate
      )
      v-btn(v-else color="primary" @click="handleSubmit") Thêm
      v-btn(color="primary" @click="isOpen = false") Đóng
</template>
