#include "main.h"

/* USER CODE BEGIN Includes */
#include "blink.h"
/* USER CODE END Includes */

int main(void)
{
  HAL_Init();
  SystemClock_Config();
  MX_GPIO_Init();

  /* USER CODE BEGIN 2 */
  // start the blink
  blink_start();
  /* USER CODE END 2 */

  while (1)
  {
    /* USER CODE BEGIN 3 */
    // call blink_step
    blink_step();
    /* USER CODE END 3 */
  }
}
